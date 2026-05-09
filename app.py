from flask import Flask, redirect, url_for, render_template, request, session, flash
from flask_session import Session
from otp import genotp
from cmail import send_mail
import bcrypt
import os
import time 
from datetime import datetime , timedelta ,time as dtime
import uuid
from uuid import uuid4
from uuid import UUID
import razorpay
from werkzeug.utils import secure_filename
client = razorpay.Client(auth=("rzp_test_Ry6kUuCToGLHZW", "7htdaHlVlg9HXCRtcR9kTmH5" ))

# ---------------- APP CONFIG ----------------
app = Flask(__name__)
app.secret_key = 'code@13'

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
TUTOR_FOLDER = os.path.join(UPLOAD_FOLDER, 'tutors')
STUDENT_FOLDER = os.path.join(UPLOAD_FOLDER, 'students')
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'webp' }
MAX_CONTENT_LENGTH = 6 * 1024 * 1024  # 6MB
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
os.makedirs(TUTOR_FOLDER, exist_ok=True)
os.makedirs(STUDENT_FOLDER, exist_ok=True)
from mysql.connector import connection

app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# ---------------- DATABASE ----------------
def get_db():
    return connection.MySQLConnection(
        user='root',
        host='localhost',
        password='Sameera2207',
        database='tutor',
        autocommit=False
    )

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ---------------- HOME ----------------
@app.route('/')
def index():
    return render_template('welcome.html')


# ---------------- TUTOR REGISTER ----------------
@app.route('/tutor_register', methods=['GET', 'POST'])
def tutor_register():
    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        password = request.form['password'].strip()

        db = get_db()
        cursor = db.cursor(buffered=True)
        cursor.execute(
            "SELECT COUNT(*) FROM tutordata WHERE tutoremail=%s",
            (email,)
        )
        exists = cursor.fetchone()[0]
        cursor.close()
        db.close()


        if exists:
            flash('Email already registered')
            return redirect(url_for('tutor_register'))

        otp = str(genotp())

        session['tutor_data'] = {
            'name': name,
            'email': email,
            'password': password,
            'otp': otp,
            'time': time.time()
        }

        send_mail(
            subject='Tutor Registration OTP',
            body=f'Your OTP is {otp}',
            to=email
        )

        flash('OTP sent to your email')
        return redirect(url_for('tutor_otp_verify'))

    return render_template('tutor_register.html')


# ---------------- OTP VERIFY ----------------
@app.route('/tutor_otp_verify', methods=['GET', 'POST'])
def tutor_otp_verify():
    tutor = session.get('tutor_data')

    if not tutor:
        flash('OTP session expired')
        return redirect(url_for('tutor_register'))

    if time.time() - tutor['time'] > 300:
        session.pop('tutor_data')
        flash('OTP expired')
        return redirect(url_for('tutor_register'))

    if request.method == 'POST':
        if request.form['otp'] == tutor['otp']:
            hashed = bcrypt.hashpw(
                tutor['password'].encode(),
                bcrypt.gensalt()
            )

            db = get_db()
            cursor = db.cursor(buffered=True)
            cursor.execute(
                """INSERT INTO tutordata
                   (tutorid, tutorname, tutoremail, tutorpassword)
                   VALUES (UUID_TO_BIN(UUID()), %s, %s, %s)""",
                (tutor['name'], tutor['email'], hashed)
            )
            cursor.close()
            db.close()


            session.pop('tutor_data')
            flash('Registration successful. Please login.')
            return redirect(url_for('tutor_login'))

        flash('Invalid OTP')

    return render_template('tutor_otp.html')


# ---------------- TUTOR LOGIN ----------------
@app.route('/tutor_login', methods=['GET', 'POST'])
def tutor_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        db = get_db()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM tutordata WHERE tutoremail=%s",
            (email,)
        )
        tutor = cursor.fetchone()
        cursor.close()
        db.close()


        if tutor and bcrypt.checkpw(password.encode(), tutor['tutorpassword']):                  # 🔥 IMPORTANT
            session['tutor_email'] = email       # ✅ SINGLE SESSION KEY
            flash('Login successful', 'success')
            return redirect(url_for('tutor_dashboard'))

        flash('Invalid credentials','danger')

    return render_template('tutor_login.html')


# ---------------- DASHBOARD ----------------
@app.route('/tutor/dashboard')
def tutor_dashboard():
    print("SESSION DATA:", dict(session))


    if 'tutor_email' not in session:
        return redirect(url_for('tutor_login'))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # ---------------- TUTOR DETAILS ----------------
    cursor.execute("""
        SELECT tutorid, tutorname, tutoremail, qualification,
               experience, profile_pic
        FROM tutordata
        WHERE tutoremail=%s
    """, (session['tutor_email'],))
    tutor = cursor.fetchone()

    if not tutor:
        cursor.close()
        db.close()
        return redirect(url_for('tutor_login'))

    tutor_id = tutor['tutorid']

    # ---------------- SUBJECTS ----------------
    cursor.execute("""
        SELECT s.subject_name
        FROM tutor_subjects ts
        JOIN subjects s ON s.subject_id = ts.subject_id
        WHERE ts.tutor_id=%s
    """, (tutor_id,))
    subject_names = [r['subject_name'] for r in cursor.fetchall()]

    cursor.execute("""
        SELECT MIN(hourly_rate) AS min_rate
        FROM tutor_subjects
        WHERE tutor_id=%s
    """, (tutor_id,))
    rate_row = cursor.fetchone()
    min_rate = rate_row['min_rate'] if rate_row else None

    # ---------------- SESSIONS ----------------
    cursor.execute("""
        SELECT
    s.session_id,
    sd.studentname,
    subj.subject_name,
    s.session_date,
    s.session_time,
    s.duration,
    s.status,
    s.payment_status,
    s.amount
FROM sessions s
JOIN studentdata sd ON sd.studentid = s.student_id
JOIN subjects subj ON subj.subject_id = s.subject_id
WHERE s.tutor_id = %s
ORDER BY s.session_date DESC, s.session_time DESC


    """, (tutor_id,))

    sessions = cursor.fetchall()

    now = datetime.now()

    for s in sessions:
        # ---- SAFE TIME HANDLING (NO datetime.combine) ----
        session_seconds = (
            s['session_date'].toordinal() * 86400 +
            s['session_time'].seconds
        )

        now_seconds = (
            now.date().toordinal() * 86400 +
            now.time().hour * 3600 +
            now.time().minute * 60
        )

        session_end = session_seconds + (s['duration'] * 3600)

        # ---- AUTO CANCEL ----
        if (
            s['status'] == 'pending'
            and now_seconds > session_end
        ):
            s['status'] = 'cancelled'

            cursor.execute("""
                UPDATE sessions
                SET status='cancelled'
                WHERE session_id=%s
            """, (s['session_id'],))
            db.commit()

        # ---- FLAGS FOR HTML ----
        s['can_accept'] = (
            s['status'] == 'pending'
            and now_seconds < session_seconds
        )

        s['paid'] = (s['payment_status'] == 'paid')

    cursor.close()
    db.close()

    return render_template(
        'tutor_dashboard.html',
        tutor=tutor,
        subject_names=subject_names,
        min_rate=min_rate,
        sessions=sessions
    )


# ---------------- COMPLETE PROFILE ----------------
@app.route('/tutor_complete_profile', methods=['GET', 'POST'])
def tutor_complete_profile():
    if 'tutor_email' not in session:
        flash('Please login first', 'warning')
        return redirect(url_for('tutor_login'))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # Fetch tutor basic info
    cursor.execute("SELECT * FROM tutordata WHERE tutoremail=%s", (session['tutor_email'],))
    tutor = cursor.fetchone()

    # Fetch tutor's existing subjects & rates
    cursor.execute("SELECT subject_id, hourly_rate FROM tutor_subjects WHERE tutor_id=%s", (tutor['tutorid'],))
    rows = cursor.fetchall()
    tutor_subject_ids = [row['subject_id'] for row in rows]
    tutor_subject_rates = {row['subject_id']: row['hourly_rate'] for row in rows}

    # Fetch categories & subjects for the form
    cursor.execute("SELECT * FROM categories")
    categories_raw = cursor.fetchall()
    categories = []
    for cat in categories_raw:
        cursor.execute("SELECT * FROM subjects WHERE category_id=%s", (cat['category_id'],))
        subjects = cursor.fetchall()
        categories.append({
            'category_name': cat['category_name'],
            'subjects': subjects
        })

    if request.method == 'POST':
        qualification = request.form.get('qualification', '').strip()
        experience = request.form.get('experience', '').strip()

        # Update subjects
        selected_subjects = request.form.getlist('subject_id[]')
        hourly_rates = request.form.getlist('hourly_rate[]')

        # Handle profile picture upload
        profile_pic = tutor['profile_pic']
        file = request.files.get('profile_pic')
        if file and file.filename != '':
            ext = file.filename.rsplit('.', 1)[1].lower()
            if ext in ALLOWED_EXTENSIONS:
                filename = f"tutor_{uuid.uuid4().hex}.{ext}"
                file.save(os.path.join(UPLOAD_FOLDER, 'tutors', filename))
                profile_pic = filename
            else:
                flash('Invalid file type. Allowed: jpg, jpeg, png, gif, webp', 'danger')
                return redirect(request.url)

        # Update tutor data
        cursor.execute("""
            UPDATE tutordata
            SET qualification=%s, experience=%s, profile_pic=%s
            WHERE tutorid=%s
        """, (qualification, experience, profile_pic, tutor['tutorid']))

        # Update tutor_subjects table
        cursor.execute("DELETE FROM tutor_subjects WHERE tutor_id=%s", (tutor['tutorid'],))
        for sub_id, rate in zip(selected_subjects, hourly_rates):
            if rate.strip() != '':
                cursor.execute(
                    "INSERT INTO tutor_subjects (tutor_id, subject_id, hourly_rate) VALUES (%s, %s, %s)",
                    (tutor['tutorid'], sub_id, rate)
                )

        # ✅ Commit the changes
        db.commit()

        cursor.close()
        db.close()

        flash('Profile updated successfully ✅', 'success')
        return redirect(url_for('tutor_dashboard'))

    cursor.close()
    db.close()

    return render_template(
        'tutor_complete_profile.html',
        tutor=tutor,
        categories=categories,
        tutor_subject_ids=tutor_subject_ids,
        tutor_subject_rates=tutor_subject_rates
    )


@app.route('/tutor_upload_photo', methods=['POST'])
def tutor_upload_photo():

    if 'tutor_email' not in session:
        return redirect(url_for('tutor_login'))

    file = request.files.get('profile_pic')

    if not file or file.filename == '':
        flash('No file selected')
        return redirect(url_for('tutor_dashboard'))

    if not allowed_file(file.filename):
        flash('Invalid file type')
        return redirect(url_for('tutor_dashboard'))

    filename = secure_filename(file.filename)
    unique_name = f"{int(time.time())}_{filename}"
    save_path = os.path.join(TUTOR_FOLDER, unique_name)

    file.save(save_path)

    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE tutordata SET profile_pic=%s WHERE tutoremail=%s",
        (unique_name, session['tutor_email'])
    )
    cursor.close()
    db.close()



    flash('Profile picture updated ✅')
    return redirect(url_for('tutor_dashboard'))


# ---------------- LOGOUT ----------------
@app.route('/tutor_logout')
def tutor_logout():
    session.clear()      # 🔥 CLEAR EVERYTHING
    flash('Logged out successfully')
    return redirect(url_for('index'))

@app.route('/student_register', methods=['GET', 'POST'])
def student_register():
    if request.method == 'POST':
        name = request.form.get('name').strip()
        email = request.form.get('email').strip()
        password = request.form.get('password').strip()

        db = get_db()
        cursor = db.cursor(buffered=True)
        cursor.execute(
            "SELECT COUNT(*) FROM studentdata WHERE studentemail=%s",
            (email,)
        )
        exists = cursor.fetchone()[0]
        cursor.close()
        db.close()

        if exists:
            flash('Email already registered', 'danger')
            return redirect(url_for('student_register'))

        otp = str(genotp())

        session['student_data'] = {
            'name': name,
            'email': email,
            'password': password,   # TEMP only (session)
            'otp': otp,
            'time': time.time()
        }

        send_mail(
            subject='Student Registration OTP',
            body=f'Your OTP is {otp}',
            to=email
        )

        flash('OTP sent to your email', 'success')
        return redirect(url_for('student_otp_verify'))

    return render_template('student_register.html')
@app.route('/student_otp_verify', methods=['GET', 'POST'])
def student_otp_verify():
    student = session.get('student_data')
    if not student:
        flash('Session expired. Please register again.', 'danger')
        return redirect(url_for('student_register'))

    if request.method == 'POST':
        entered_otp = request.form.get('otp').strip()

        # OTP expiry check (5 min)
        if time.time() - student['time'] > 300:
            session.pop('student_data', None)
            flash('OTP expired. Please register again.', 'danger')
            return redirect(url_for('student_register'))

        if entered_otp != student['otp']:
            flash('Invalid OTP. Please try again.', 'danger')
            return redirect(url_for('student_otp_verify'))

        # ✅ HASH PASSWORD HERE (IMPORTANT)
        hashed_pw = bcrypt.hashpw(
            student['password'].encode('utf-8'),
            bcrypt.gensalt()
        )

        db = get_db()
        cursor = db.cursor(buffered=True)
        cursor.execute("""
            INSERT INTO studentdata
            (studentid, studentname, studentemail, studentpassword)
            VALUES (%s, %s, %s, %s)
        """, (
            uuid.uuid4().bytes,
            student['name'],
            student['email'],
            hashed_pw
        ))
        db.commit()
        cursor.close()
        db.close()

        session.pop('student_data', None)
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('student_login'))

    return render_template('student_otp.html')
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM studentdata WHERE studentemail=%s",
            (email,)
        )
        student = cursor.fetchone()
        cursor.close()
        db.close()

        try:
            if student and bcrypt.checkpw(
                password.encode('utf-8'),
                student['studentpassword']
            ):
                session['student_email'] = student['studentemail']
                flash('Login successful', 'success')
                return redirect(url_for('student_dashboard'))
            else:
                flash('Invalid email or password', 'danger')
        except ValueError:
            flash(
                'Account data corrupted. Please register again.',
                'danger'
            )

    return render_template('student_login.html')


@app.route('/student_dashboard')
def student_dashboard():
    if 'student_email' not in session:
        flash('Please login first', 'warning')
        return redirect(url_for('student_login'))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    # ---------------- STUDENT DETAILS ----------------
    cursor.execute("""
        SELECT studentid, studentname, studentemail, phone, class_level,
               IFNULL(profile_pic, 'default.jpg') AS profile_pic
        FROM studentdata
        WHERE studentemail = %s
    """, (session['student_email'],))
    student = cursor.fetchone()

    # ---------------- FETCH SESSIONS ----------------
    cursor.execute("""
        SELECT 
            s.session_id,
            s.session_date,
            s.session_time,
            s.duration,
            s.amount,
            s.status,
            s.payment_status,
            t.tutorname,
            sub.subject_name
        FROM sessions s
        JOIN tutordata t ON t.tutorid = s.tutor_id
        JOIN subjects sub ON sub.subject_id = s.subject_id
        WHERE s.student_id = %s
        ORDER BY s.session_date DESC, s.session_time DESC
    """, (student['studentid'],))
    sessions = cursor.fetchall()

    now = datetime.now()

    for s in sessions:
        # ---------------- CONVERT SESSION TIME ----------------
        if isinstance(s['session_time'], timedelta):
            total_seconds = s['session_time'].total_seconds()
            hours = int(total_seconds // 3600)
            minutes = int((total_seconds % 3600) // 60)
            s['session_time'] = dtime(hour=hours, minute=minutes)
        elif isinstance(s['session_time'], str):
            hours, minutes, *_ = map(int, s['session_time'].split(':'))
            s['session_time'] = dtime(hour=hours, minute=minutes)

        # ---------------- COMBINE DATE + TIME ----------------
        session_start = datetime.combine(s['session_date'], s['session_time'])
        session_end = session_start + timedelta(hours=s['duration'])

        # ---------- DEFAULT FLAGS ----------
        s['can_pay'] = False
        s['can_join'] = False
        s['completed'] = False

        # ---------- AUTO-CANCEL PAST PENDING/ACCEPTED ----------
        if s['status'] in ['pending', 'accepted'] and now > session_end:
            s['status'] = 'cancelled'
            cursor.execute(
                "UPDATE sessions SET status='cancelled' WHERE session_id=%s",
                (s['session_id'],)
            )
            db.commit()

        # ---------- PAYMENT WINDOW ----------
        if s['status'] == 'accepted' and s['payment_status'] == 'unpaid' and now < session_start:
            s['can_pay'] = True

        # ---------- JOIN CLASS ----------
        if s['payment_status'] == 'paid':
            if session_start <= now <= session_end:
                s['can_join'] = True
            elif now > session_end:
                s['completed'] = True

    cursor.close()
    db.close()

    return render_template('student_dashboard.html', student=student, sessions=sessions)

@app.route('/student_upload_photo', methods=['POST'])
def student_upload_photo():

    if 'student_email' not in session:
        return redirect(url_for('student_login'))

    file = request.files.get('profile_pic')

    if not file or file.filename == '':
        flash('No file selected')
        return redirect(url_for('student_dashboard'))

    if not allowed_file(file.filename):
        flash('Invalid file type')
        return redirect(url_for('student_dashboard'))

    filename = secure_filename(file.filename)
    unique_name = f"{int(time.time())}_{filename}"
    save_path = os.path.join(STUDENT_FOLDER, unique_name)

    file.save(save_path)

    db = get_db()
    cursor = db.cursor(buffered=True)
    cursor.execute(
        "UPDATE studentdata SET profile_pic=%s WHERE studentemail=%s",
        (unique_name, session['student_email'])
    )
    cursor.close()
    db.close()


    flash('Profile picture updated ✅')
    return redirect(url_for('student_dashboard'))
@app.route('/student_complete_profile', methods=['GET', 'POST'])
def student_complete_profile():
    if 'student_email' not in session:
        flash('Please login first', 'warning')
        return redirect(url_for('student_login'))

    db = get_db()
    cursor = db.cursor(dictionary=True)
    

    # Fetch student basic info
    cursor.execute(
        "SELECT studentid, studentname, studentemail, profile_pic FROM studentdata WHERE studentemail=%s",
        (session['student_email'],)
    )
    student = cursor.fetchone()

    if request.method == 'POST':
        phone = request.form.get('phone')
        class_level = request.form.get('class_level')

        # Keep existing profile pic by default
        profile_pic = student['profile_pic']

        # Handle image upload
        file = request.files.get('profile_pic')
        if file and file.filename != '':
            ext = file.filename.rsplit('.', 1)[1].lower()
            if ext in ALLOWED_EXTENSIONS:
                # Generate a safe, unique filename
                filename = f"student_{uuid.uuid4().hex}.{ext}"
                file.save(os.path.join(STUDENT_FOLDER, filename))
                profile_pic = filename
            else:
                flash('Invalid file type. Allowed types: jpg, jpeg, png, gif, webp', 'danger')
                return redirect(request.url)

        # Update student data
        cursor.execute("""
            UPDATE studentdata 
            SET phone=%s, class_level=%s, profile_pic=%s 
            WHERE studentid=%s
        """, (phone, class_level, profile_pic, student['studentid']))

        cursor.close()
        db.close()


        flash('Profile completed successfully ✅', 'success')
        return redirect(url_for('student_dashboard'))

    cursor.close()
    db.close()

    return render_template('student_complete_profile.html', student=student)

@app.route('/student_logout')
def student_logout():
    session.pop('student_email', None)
    flash('Logged out successfully')
    return redirect(url_for('index'))
@app.route('/find_tutors')
def find_tutors():

    db = get_db()
    cursor = db.cursor(dictionary=True)


    subject = request.args.get('subject')

    query = """
        SELECT 
            BIN_TO_UUID(t.tutorid) AS tutorid,
            t.tutorname,
            t.qualification,
            t.experience,
            t.profile_pic,
            MIN(ts.hourly_rate) AS min_rate,
            GROUP_CONCAT(s.subject_name SEPARATOR ', ') AS subjects
        FROM tutordata t
        JOIN tutor_subjects ts 
            ON ts.tutor_id = t.tutorid
        JOIN subjects s
            ON s.subject_id = ts.subject_id
    """

    params = []

    if subject:
        query += " WHERE s.subject_name LIKE %s "
        params.append(f"%{subject}%")

    query += """
        GROUP BY 
            t.tutorid,
            t.tutorname,
            t.qualification,
            t.experience,
            t.profile_pic
        ORDER BY t.tutorname
    """

    cursor.execute(query, params)
    tutors = cursor.fetchall()
    cursor.close()
    db.close()


    return render_template(
        'find_tutors.html',
        tutors=tutors,
        selected_subject=subject
    )



@app.route('/view_tutor_profile/<tutorid>')
def view_tutor_profile(tutorid):

    db = get_db()
    cursor = db.cursor(dictionary=True)


    cursor.execute("""
        SELECT BIN_TO_UUID(tutorid) AS tutorid, tutorname, qualification, experience, profile_pic
        FROM tutordata
        WHERE tutorid = UUID_TO_BIN(%s)
    """, (tutorid,))
    tutor = cursor.fetchone()

    if not tutor:
        flash('Tutor not found')
        return redirect(url_for('find_tutors'))

    if not tutor['profile_pic']:
        tutor['profile_pic'] = 'default.jpg'

    cursor.execute("""
        SELECT 
            s.subject_id,
            s.subject_name,
            ts.hourly_rate
        FROM tutor_subjects ts
        JOIN subjects s ON s.subject_id = ts.subject_id
        WHERE ts.tutor_id = UUID_TO_BIN(%s)
    """, (tutorid,))
    subjects = cursor.fetchall()

    cursor.close()
    db.close()


    return render_template(
        'view_tutor_profile.html',
        tutor=tutor,
        subjects=subjects
    )


@app.route('/book_tutor/<tutor_id>', methods=['POST'])
def book_tutor(tutor_id):

    # ---------- LOGIN CHECK ----------
    if 'student_email' not in session:
        flash('Please login to book a tutor', 'warning')
        return redirect(url_for('student_login'))

    subject_id = request.form.get('subject_id')
    topic_id = request.form.get('topic_id')
    session_date = request.form.get('session_date')
    session_time = request.form.get('session_time')
    duration = int(request.form.get('duration', 1))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    try:
        # ---------- GET STUDENT ----------
        cursor.execute(
            "SELECT studentid, studentname, studentemail FROM studentdata WHERE studentemail=%s",
            (session['student_email'],)
        )
        student = cursor.fetchone()

        if not student:
            flash('Student not found', 'danger')
            return redirect(url_for('student_login'))

        # ---------- DATETIME PARSE ----------
        session_start = datetime.strptime(
            f"{session_date} {session_time}",
            "%Y-%m-%d %H:%M"
        )
        session_end = session_start + timedelta(hours=duration)

        if session_start <= datetime.now():
            flash('⛔ You cannot book a class in the past', 'danger')
            return redirect(url_for('student_dashboard'))

        # =====================================================
        # ✅ STUDENT TIME CONFLICT CHECK
        # =====================================================
        cursor.execute("""
            SELECT session_date, session_time, duration
            FROM sessions
            WHERE student_id=%s
            AND status IN ('pending','accepted')
        """, (student['studentid'],))

        student_sessions = cursor.fetchall()

        for s in student_sessions:
            existing_start = datetime.strptime(
                f"{s['session_date']} {s['session_time']}",
                "%Y-%m-%d %H:%M:%S"
            )
            existing_end = existing_start + timedelta(hours=s['duration'])

            if session_start < existing_end and session_end > existing_start:
                flash('⚠️ You already have another class at this time', 'warning')
                return redirect(url_for('student_dashboard'))

        # =====================================================
        # ✅ TUTOR TIME CONFLICT CHECK
        # =====================================================
        cursor.execute("""
            SELECT session_date, session_time, duration
            FROM sessions
            WHERE tutor_id=%s
            AND status IN ('pending','accepted')
        """, (UUID(tutor_id).bytes,))

        tutor_sessions = cursor.fetchall()

        for s in tutor_sessions:
            existing_start = datetime.strptime(
                f"{s['session_date']} {s['session_time']}",
                "%Y-%m-%d %H:%M:%S"
            )
            existing_end = existing_start + timedelta(hours=s['duration'])

            if session_start < existing_end and session_end > existing_start:
                flash('❌ Tutor is not available at this time', 'danger')
                return redirect(url_for('find_tutors'))

        # =====================================================
        # ✅ GET HOURLY RATE
        # =====================================================
        cursor.execute("""
            SELECT hourly_rate FROM tutor_subjects
            WHERE tutor_id=%s AND subject_id=%s
        """, (UUID(tutor_id).bytes, subject_id))

        rate = cursor.fetchone()
        if not rate:
            flash('Tutor rate not found', 'danger')
            return redirect(url_for('find_tutors'))

        amount = rate['hourly_rate'] * duration

        # =====================================================
        # ✅ INSERT SESSION
        # =====================================================
        cursor.execute("""
            INSERT INTO sessions
            (student_id, tutor_id, subject_id, topic_id,
             session_date, session_time, duration,
             amount, status, payment_status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,'pending','unpaid')
        """, (
            student['studentid'],
            UUID(tutor_id).bytes,
            subject_id,
            topic_id,
            session_date,
            session_start.time(),
            duration,
            amount
        ))

        db.commit()

        # =====================================================
        # ✅ EMAIL TUTOR
        # =====================================================
        cursor.execute("""
            SELECT tutoremail, tutorname FROM tutordata WHERE tutorid=%s
        """, (UUID(tutor_id).bytes,))

        tutor = cursor.fetchone()

        if tutor:
            send_mail(
                subject="📚 New Booking Request",
                body=f"""
Hello {tutor['tutorname']},

You have received a new tutoring request.

Student: {student['studentname']}
Date: {session_date}
Time: {session_time}
Duration: {duration} hour(s)

Please login to accept or reject the request.
""",
                to=tutor['tutoremail']
            )

        flash('📨 Booking request sent. Please wait for tutor approval.', 'success')
        return redirect(url_for('student_dashboard'))

    except Exception as e:
        db.rollback()
        flash(str(e), 'danger')
        return redirect(url_for('student_dashboard'))

    finally:
        cursor.close()
        db.close()



@app.route('/get_topics/<int:subject_id>')
def get_topics(subject_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT topic_id, topic_name FROM topics WHERE subject_id=%s",
        (subject_id,)
    )
    topics = cursor.fetchall()

    cursor.close()
    db.close()

    return {"topics": topics}

@app.route('/tutor_respond_booking/<int:session_id>')
def tutor_respond_booking(session_id):

    # ---------- LOGIN CHECK ----------
    if 'tutor_email' not in session:
        flash("Login required", "warning")
        return redirect(url_for('tutor_login'))

    action = request.args.get('action')
    if action not in ['accept', 'reject']:
        flash("Invalid action", "danger")
        return redirect(url_for('tutor_dashboard'))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    try:
        # ---------- FETCH BOOKING ----------
        cursor.execute("""
            SELECT s.*, sd.studentemail, sd.studentname
            FROM sessions s
            JOIN studentdata sd ON sd.studentid = s.student_id
            WHERE s.session_id = %s
        """, (session_id,))
        booking = cursor.fetchone()

        if not booking:
            flash("Booking not found", "danger")
            return redirect(url_for('tutor_dashboard'))

        # ---------- VERIFY TUTOR ----------
        cursor.execute(
            "SELECT tutorid, tutorname FROM tutordata WHERE tutoremail=%s",
            (session['tutor_email'],)
        )
        tutor = cursor.fetchone()

        if not tutor or booking['tutor_id'] != tutor['tutorid']:
            flash("Unauthorized access", "danger")
            return redirect(url_for('tutor_dashboard'))

        # =====================================================
        # ✅ ACCEPT BOOKING
        # =====================================================
        if action == 'accept':

            # ---- FIX: convert timedelta -> time ----
            if isinstance(booking['session_time'], timedelta):
                seconds = booking['session_time'].seconds
                hours = seconds // 3600
                minutes = (seconds % 3600) // 60
                session_time = dtime(hour=hours, minute=minutes)
            else:
                session_time = booking['session_time']

            start = datetime.combine(booking['session_date'], session_time)
            end = start + timedelta(hours=booking['duration'])

            # ---------- TUTOR CONFLICT CHECK ----------
            cursor.execute("""
                SELECT session_date, session_time, duration
                FROM sessions
                WHERE tutor_id=%s
                AND status='accepted'
                AND session_id != %s
            """, (tutor['tutorid'], session_id))

            existing_sessions = cursor.fetchall()

            for s in existing_sessions:
                if isinstance(s['session_time'], timedelta):
                    sec = s['session_time'].seconds
                    h = sec // 3600
                    m = (sec % 3600) // 60
                    existing_time = dtime(hour=h, minute=m)
                else:
                    existing_time = s['session_time']

                existing_start = datetime.combine(s['session_date'], existing_time)
                existing_end = existing_start + timedelta(hours=s['duration'])

                if start < existing_end and end > existing_start:
                    flash("❌ You already have another class at this time", "danger")
                    return redirect(url_for('tutor_dashboard'))

            # ---------- ACCEPT ----------
            cursor.execute(
                "UPDATE sessions SET status='accepted' WHERE session_id=%s",
                (session_id,)
            )

            send_mail(
                subject="✅ Tutor Accepted Your Booking",
                body=f"""
Hello {booking['studentname']},

Good news 🎉  
Tutor {tutor['tutorname']} has accepted your session.

Date: {booking['session_date']}
Time: {session_time.strftime('%H:%M')}

Please login and complete payment.
""",
                to=booking['studentemail']
            )

            flash("Booking accepted ✅", "success")

        # =====================================================
        # ❌ REJECT BOOKING
        # =====================================================
        elif action == 'reject':
            cursor.execute(
                "UPDATE sessions SET status='rejected' WHERE session_id=%s",
                (session_id,)
            )

            send_mail(
                subject="❌ Tutor Rejected Your Booking",
                body=f"""
Hello {booking['studentname']},

Unfortunately, the tutor has rejected your booking.

Please try booking another tutor.
""",
                to=booking['studentemail']
            )

            flash("Booking rejected ❌", "warning")

        db.commit()

    except Exception as e:
        db.rollback()
        flash(str(e), "danger")

    finally:
        cursor.close()
        db.close()

    return redirect(url_for('tutor_dashboard'))
@app.route('/pay_session/<int:session_id>')
def pay_session(session_id):
    if 'student_email' not in session:
        flash('Please login first')
        return redirect(url_for('student_login'))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT amount, status, payment_status
        FROM sessions
        WHERE session_id=%s
    """, (session_id,))
    sess = cursor.fetchone()

    if not sess or sess['status'] != 'accepted' or sess['payment_status'] == 'paid':
        flash('Payment not allowed')
        return redirect(url_for('student_dashboard'))

    amount_paise = int(sess['amount'] * 100)

    order = client.order.create({
        "amount": amount_paise,
        "currency": "INR",
        "payment_capture": "1"
    })

    cursor.execute("""
        INSERT INTO tutor_payments(session_id, razorpay_order_id, amount)
        VALUES (%s, %s, %s)
    """, (session_id, order['id'], sess['amount']))
    db.commit()      # ✅ COMMIT FIRST (if INSERT/UPDATE/DELETE)
    cursor.close()
    db.close()       # ✅ CLOSE CONNECTION


    return render_template(
        'pay_session.html',
        order=order,
        amount=sess['amount']
    )

@app.route('/session_payment_success', methods=['POST'])
def session_payment_success():
    data = request.form

    try:
        client.utility.verify_payment_signature({
            'razorpay_order_id': data['razorpay_order_id'],
            'razorpay_payment_id': data['razorpay_payment_id'],
            'razorpay_signature': data['razorpay_signature']
        })
    except:
        flash('Payment verification failed')
        return redirect(url_for('student_dashboard'))

    db = get_db()
    cursor = db.cursor(buffered=True)
    cursor.execute("""
        UPDATE tutor_payments
        SET razorpay_payment_id=%s, status='PAID'
        WHERE razorpay_order_id=%s
    """, (data['razorpay_payment_id'], data['razorpay_order_id']))

    cursor.execute("""
        UPDATE sessions
        SET payment_status='paid'
        WHERE session_id = (
            SELECT session_id FROM tutor_payments
            WHERE razorpay_order_id=%s
        )
    """, (data['razorpay_order_id'],))

    db.commit()      # ✅ COMMIT FIRST (if INSERT/UPDATE/DELETE)
    cursor.close()
    db.close()       # ✅ CLOSE CONNECTION

    flash('Payment successful 🎉')
    return redirect(url_for('student_dashboard'))

@app.route('/join_class/<int:session_id>')
def join_class(session_id):

    if 'student_email' not in session and 'tutor_email' not in session:
        flash("Login required", "warning")
        return redirect(url_for('index'))

    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.*, 
               st.studentname,
               t.tutorname,
               sub.subject_name,
               tp.topic_name
        FROM sessions s
        JOIN studentdata st ON st.studentid = s.student_id
        JOIN tutordata t ON t.tutorid = s.tutor_id
        JOIN subjects sub ON sub.subject_id = s.subject_id
        LEFT JOIN topics tp ON tp.topic_id = s.topic_id
        WHERE s.session_id=%s
    """, (session_id,))

    sess = cursor.fetchone()

    if not sess:
        flash("Session not found", "danger")
        return redirect(url_for('index'))

    # ---------- TIME CHECK ----------
    now = datetime.now()

    # Convert session_time safely
    if isinstance(sess['session_time'], timedelta):
        sec = sess['session_time'].seconds
        h = sec // 3600
        m = (sec % 3600) // 60
        session_time = dtime(hour=h, minute=m)
    else:
        session_time = sess['session_time']

    start = datetime.combine(sess['session_date'], session_time)
    end = start + timedelta(hours=sess['duration'])

    if now < start:
        flash("Class has not started yet ⏳", "info")
        return redirect(request.referrer or url_for('index'))

    if now > end:
        flash("Class already ended ❌", "warning")
        return redirect(request.referrer or url_for('index'))

    # ---------- MARK START ----------
    if not sess['started_at']:
        cursor.execute(
            "UPDATE sessions SET started_at=%s WHERE session_id=%s",
            (now, session_id)
        )
        db.commit()

    is_tutor = 'tutor_email' in session

    cursor.close()
    db.close()

    return render_template(
        'live_class.html',
        sess=sess,
        start=start,
        end=end,
        is_tutor=is_tutor
    )
@app.route('/end_class/<int:session_id>')
def end_class(session_id):

    if 'tutor_email' not in session:
        flash("Unauthorized", "danger")
        return redirect(url_for('index'))

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE sessions
        SET ended_at=%s, status='completed'
        WHERE session_id=%s
    """, (datetime.now(), session_id))

    db.commit()
    cursor.close()
    db.close()

    flash("Session ended successfully 🎉 Keep learning!", "success")
    return redirect(url_for('tutor_dashboard'))

# ---------------- RUN ----------------
if __name__=='__main__':
    app.run(debug=True,use_reloader=True)
