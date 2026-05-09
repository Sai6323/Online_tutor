import smtplib
from email.message import EmailMessage

def send_mail(to, subject, body):
    """
    Send an email using Gmail SMTP.
    Handles network errors gracefully.
    """

    # Gmail SMTP server settings
    smtp_host = 'smtp.gmail.com'
    smtp_port = 465  # SSL port

    msg = EmailMessage()
    msg['From'] = 'abdulsameera35@gmail.com'
    msg['To'] = to
    msg['Subject'] = subject
    msg.set_content(body)

    try:
        # Connect to Gmail SMTP server
        with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
            server.login('abdulsameera35@gmail.com', 'joqd xcjt nzie mdtl')
            server.send_message(msg)
            print(f"Email sent to {to}")
    except smtplib.SMTPAuthenticationError:
        print("Failed to login. Check your email or app password.")
    except smtplib.SMTPConnectError:
        print("Failed to connect to the SMTP server. Check your internet or firewall.")
    except smtplib.SMTPException as e:
        print(f"SMTP error occurred: {e}")
    except Exception as e:
        print(f"General error occurred: {e}")
