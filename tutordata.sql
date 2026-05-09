-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: tutor
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `categories`
--

DROP TABLE IF EXISTS `categories`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `categories` (
  `category_id` int NOT NULL AUTO_INCREMENT,
  `category_name` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`category_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `categories`
--

LOCK TABLES `categories` WRITE;
/*!40000 ALTER TABLE `categories` DISABLE KEYS */;
INSERT INTO `categories` VALUES (1,'IT'),(2,'School'),(3,'Languages'),(4,'Competitive Exams');
/*!40000 ALTER TABLE `categories` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sessions`
--

DROP TABLE IF EXISTS `sessions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sessions` (
  `session_id` int NOT NULL AUTO_INCREMENT,
  `student_id` binary(16) DEFAULT NULL,
  `tutor_id` binary(16) DEFAULT NULL,
  `subject_id` int DEFAULT NULL,
  `topic_id` int DEFAULT NULL,
  `session_date` date DEFAULT NULL,
  `session_time` time DEFAULT NULL,
  `duration` int DEFAULT NULL,
  `amount` decimal(10,2) DEFAULT NULL,
  `status` enum('pending','accepted','paid','completed','rejected','cancelled') NOT NULL DEFAULT 'pending',
  `payment_status` enum('unpaid','paid') DEFAULT 'unpaid',
  `started_at` datetime DEFAULT NULL,
  `ended_at` datetime DEFAULT NULL,
  PRIMARY KEY (`session_id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sessions`
--

LOCK TABLES `sessions` WRITE;
/*!40000 ALTER TABLE `sessions` DISABLE KEYS */;
INSERT INTO `sessions` VALUES (1,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',1,1,'2026-01-07','17:10:00',1,750.00,'rejected','unpaid',NULL,NULL),(2,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,114,'2026-01-07','18:30:00',1,700.00,'rejected','unpaid',NULL,NULL),(3,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,114,'2026-01-07','19:00:00',1,700.00,'cancelled','unpaid',NULL,NULL),(4,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',9,62,'2026-01-07','20:00:00',1,700.00,'cancelled','paid',NULL,NULL),(5,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',14,127,'2026-01-08','10:30:00',1,500.00,'cancelled','unpaid',NULL,NULL),(6,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',9,61,'2026-01-08','11:30:00',1,700.00,'cancelled','unpaid',NULL,NULL),(7,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',1,6,'2026-01-09','11:10:00',1,0.00,'cancelled','unpaid',NULL,NULL),(8,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',2,18,'2026-01-09','11:55:00',1,800.00,'cancelled','unpaid',NULL,NULL),(9,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',16,148,'2026-01-11','12:00:00',1,650.00,'cancelled','unpaid',NULL,NULL),(17,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,114,'2026-01-11','19:59:00',1,700.00,'cancelled','paid',NULL,NULL),(18,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',17,160,'2026-01-11','21:15:00',1,600.00,'cancelled','unpaid',NULL,NULL),(19,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,119,'2026-01-12','07:00:00',1,700.00,'cancelled','paid',NULL,NULL),(20,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',16,148,'2026-01-12','09:00:00',1,650.00,'cancelled','unpaid',NULL,NULL),(21,_binary '¨à^dîYFû•¨;JlR,,',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',2,20,'2026-01-12','20:20:00',1,400.00,'cancelled','unpaid',NULL,NULL),(22,_binary '¨à^dîYFû•¨;JlR,,',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',16,150,'2026-01-12','21:30:00',1,650.00,'cancelled','unpaid',NULL,NULL),(23,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,119,'2026-01-19','11:30:00',1,300.00,'cancelled','unpaid',NULL,NULL),(24,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',2,19,'2026-01-20','10:30:00',1,400.00,'cancelled','paid',NULL,NULL),(25,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',4,49,'2026-01-20','11:30:00',1,600.00,'cancelled','paid',NULL,NULL),(26,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',17,159,'2026-01-21','12:00:00',1,600.00,'cancelled','paid',NULL,NULL),(27,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',2,20,'2026-01-22','10:30:00',1,400.00,'cancelled','unpaid',NULL,NULL),(28,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',1,1,'2026-01-22','12:00:00',1,350.00,'cancelled','unpaid',NULL,NULL),(29,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',2,16,'2026-01-23','10:00:00',1,400.00,'cancelled','paid','2026-01-23 10:10:46',NULL),(30,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,121,'2026-01-29','10:30:00',1,300.00,'completed','paid','2026-01-29 10:30:36','2026-01-29 10:45:33'),(31,_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡',_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',16,149,'2026-01-29','11:00:00',1,200.00,'accepted','paid',NULL,NULL);
/*!40000 ALTER TABLE `sessions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `studentdata`
--

DROP TABLE IF EXISTS `studentdata`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `studentdata` (
  `studentid` binary(16) NOT NULL,
  `studentname` varchar(100) DEFAULT NULL,
  `studentemail` varchar(100) DEFAULT NULL,
  `studentpassword` varbinary(255) DEFAULT NULL,
  `profile_pic` varchar(255) DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `class_level` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`studentid`),
  UNIQUE KEY `studentemail` (`studentemail`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `studentdata`
--

LOCK TABLES `studentdata` WRITE;
/*!40000 ALTER TABLE `studentdata` DISABLE KEYS */;
INSERT INTO `studentdata` VALUES (_binary '~Uü\Î\Z\ø®\0!\Ãb\Û¡','Charishma Abdul','abdulcharishma2008@gmail.com',_binary '$2b$12$mQOL8V1o5RHsOzU9RU0W3e.7i1wQWRNCWbFfwDmQMjjMx1IWoeriC','student_96ee564cdb384be6a5d76be063460202.png','9505724738','Intermediate'),(_binary '¨à^dîYFû•¨;JlR,,','Ameera','ameera124306@gmail.com',_binary '$2b$12$ANLF.mi1FkaHXDr7x5bIYu6HELE/.Z5C3soOwrJIPiTSXeZ1kL4xy','default.jpg',NULL,NULL);
/*!40000 ALTER TABLE `studentdata` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `subjects`
--

DROP TABLE IF EXISTS `subjects`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `subjects` (
  `subject_id` int NOT NULL AUTO_INCREMENT,
  `subject_name` varchar(100) DEFAULT NULL,
  `category_id` int DEFAULT NULL,
  PRIMARY KEY (`subject_id`),
  KEY `category_id` (`category_id`),
  CONSTRAINT `subjects_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `categories` (`category_id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `subjects`
--

LOCK TABLES `subjects` WRITE;
/*!40000 ALTER TABLE `subjects` DISABLE KEYS */;
INSERT INTO `subjects` VALUES (1,'Python',1),(2,'Java',1),(3,'Web Development',1),(4,'Data Structures',1),(9,'Mathematics',2),(10,'Physics',2),(11,'Chemistry',2),(12,'Biology',2),(13,'English',3),(14,'Hindi',3),(15,'Tamil',3),(16,'Aptitude',4),(17,'Reasoning',4),(18,'Quantitative Ability',4);
/*!40000 ALTER TABLE `subjects` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `topics`
--

DROP TABLE IF EXISTS `topics`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `topics` (
  `topic_id` int NOT NULL AUTO_INCREMENT,
  `topic_name` varchar(100) DEFAULT NULL,
  `subject_id` int DEFAULT NULL,
  PRIMARY KEY (`topic_id`),
  KEY `subject_id` (`subject_id`),
  CONSTRAINT `topics_ibfk_1` FOREIGN KEY (`subject_id`) REFERENCES `subjects` (`subject_id`)
) ENGINE=InnoDB AUTO_INCREMENT=173 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `topics`
--

LOCK TABLES `topics` WRITE;
/*!40000 ALTER TABLE `topics` DISABLE KEYS */;
INSERT INTO `topics` VALUES (1,'Introduction to Python',1),(2,'Variables and Data Types',1),(3,'Control Statements',1),(4,'Functions',1),(5,'Lists, Tuples, Sets',1),(6,'Dictionaries',1),(7,'File Handling',1),(8,'Modules and Packages',1),(9,'Exception Handling',1),(10,'OOP Concepts',1),(11,'Introduction to Java',2),(12,'JDK, JRE, JVM',2),(13,'Data Types and Variables',2),(14,'Control Statements',2),(15,'OOP Concepts',2),(16,'Inheritance and Polymorphism',2),(17,'Interfaces and Abstract Classes',2),(18,'Exception Handling',2),(19,'Collections Framework',2),(20,'Multithreading',2),(21,'File Handling',2),(22,'Introduction to Web Development',3),(23,'How the Web Works (HTTP, HTTPS)',3),(24,'HTML Basics',3),(25,'HTML Forms and Tables',3),(26,'CSS Basics',3),(27,'CSS Flexbox and Grid',3),(28,'Responsive Web Design',3),(29,'Bootstrap Basics',3),(30,'JavaScript Basics',3),(31,'DOM Manipulation',3),(32,'Form Validation using JavaScript',3),(33,'Introduction to Backend',3),(34,'Flask Basics',3),(35,'Connecting Flask with Database',3),(36,'Mini Web Project',3),(37,'Introduction to Data Structures',4),(38,'Time and Space Complexity (Big O)',4),(39,'Arrays',4),(40,'Strings',4),(41,'Linked List - Singly',4),(42,'Linked List - Doubly',4),(43,'Stack and Applications',4),(44,'Queue and Circular Queue',4),(45,'Recursion',4),(46,'Searching Algorithms',4),(47,'Sorting Algorithms',4),(48,'Hashing',4),(49,'Trees - Basics',4),(50,'Binary Search Tree',4),(51,'Heap and Priority Queue',4),(52,'Graphs - Basics',4),(53,'Graph Traversals (BFS & DFS)',4),(54,'Greedy Algorithms',4),(55,'Dynamic Programming - Basics',4),(56,'Interview Problem Solving',4),(57,'Algebra - Basics',9),(58,'Linear Equations',9),(59,'Quadratic Equations',9),(60,'Polynomials',9),(61,'Functions & Graphs',9),(62,'Trigonometry - Basics',9),(63,'Trigonometric Identities',9),(64,'Matrices & Determinants',9),(65,'Probability & Statistics - Basics',9),(66,'Set Theory',9),(67,'Complex Numbers',9),(68,'Sequences & Series',9),(69,'Calculus - Differentiation',9),(70,'Calculus - Integration',9),(71,'Limits & Continuity',9),(72,'Vectors & 3D Geometry',9),(73,'Coordinate Geometry - Lines & Circles',9),(74,'Coordinate Geometry - Conics',9),(75,'Mathematical Reasoning',9),(76,'Problem Solving Techniques',9),(77,'Mechanics - Kinematics',10),(78,'Mechanics - Laws of Motion',10),(79,'Work, Energy & Power',10),(80,'Gravitation',10),(81,'Oscillations & Waves',10),(82,'Thermodynamics - Basics',10),(83,'Electrostatics',10),(84,'Current Electricity',10),(85,'Magnetism & Magnetic Effects',10),(86,'Optics - Ray & Wave Optics',10),(87,'Modern Physics - Atomic',10),(88,'Modern Physics - Nuclear',10),(89,'Atomic Structure',11),(90,'Periodic Table & Periodicity',11),(91,'Chemical Bonding',11),(92,'States of Matter',11),(93,'Thermodynamics - Chemistry',11),(94,'Equilibrium - Chemical',11),(95,'Acids, Bases & Salts',11),(96,'Redox Reactions',11),(97,'Organic Chemistry - Basics',11),(98,'Hydrocarbons',11),(99,'Alcohols, Phenols & Ethers',11),(100,'Polymers & Biomolecules',11),(101,'Cell Structure & Function',12),(102,'Genetics - Basics',12),(103,'DNA & RNA',12),(104,'Human Physiology - Digestive',12),(105,'Human Physiology - Circulatory',12),(106,'Human Physiology - Respiratory',12),(107,'Plant Physiology - Photosynthesis',12),(108,'Plant Physiology - Transport',12),(109,'Microbiology - Basics',12),(110,'Ecology & Environment',12),(111,'Evolution',12),(112,'Biotechnology - Basics',12),(113,'Grammar - Parts of Speech',13),(114,'Grammar - Tenses',13),(115,'Grammar - Active & Passive Voice',13),(116,'Vocabulary - Synonyms & Antonyms',13),(117,'Reading Comprehension',13),(118,'Writing - Essay',13),(119,'Writing - Letter',13),(120,'Writing - Report',13),(121,'Poetry - Analysis',13),(122,'Prose - Analysis',13),(123,'Vyakaran - Shabd aur Vaakya',14),(124,'Vyakaran - Kaal (Tenses)',14),(125,'Samas aur Sandhi',14),(126,'Alankar aur Chhand',14),(127,'Nibandh Lekhan',14),(128,'Patra Lekhan',14),(129,'Samasya aur Samadhan',14),(130,'Path Gyaan - Kavita',14),(131,'Path Gyaan - Gadyansh',14),(132,'Padhya aur Gadya Vishleshan',14),(133,'Vyakaran - Mozhiyaal',15),(134,'Vyakaran - Kalaigal (Tenses)',15),(135,'Padangal - Padhya & Gadhya',15),(136,'Ezuthu - Nibandham',15),(137,'Pattra Lekhanam',15),(138,'Kavithai & Kavithaigal',15),(139,'Sirappu - Alankaram',15),(140,'Padai - Gadyam & Padhyam',15),(141,'Katturai - Essay Writing',15),(142,'Tholilnutpam - Practical Writing',15),(143,'Number Systems',16),(144,'Percentages',16),(145,'Profit & Loss',16),(146,'Simple & Compound Interest',16),(147,'Time, Speed & Distance',16),(148,'Time & Work',16),(149,'Averages',16),(150,'Ratios & Proportions',16),(151,'Mensuration',16),(152,'Probability & Permutations/Combinations',16),(153,'Logical Reasoning - Syllogisms',17),(154,'Logical Reasoning - Blood Relations',17),(155,'Logical Reasoning - Directions',17),(156,'Logical Reasoning - Puzzles',17),(157,'Analytical Reasoning - Series',17),(158,'Analytical Reasoning - Coding/Decoding',17),(159,'Analytical Reasoning - Inequalities',17),(160,'Data Sufficiency',17),(161,'Seating Arrangement',17),(162,'Input/Output Reasoning',17),(163,'Algebra - Linear Equations',18),(164,'Algebra - Quadratic Equations',18),(165,'Geometry - Lines & Angles',18),(166,'Geometry - Triangles & Circles',18),(167,'Geometry - Coordinate Geometry',18),(168,'Data Interpretation - Tables & Charts',18),(169,'Data Interpretation - Graphs',18),(170,'Set Theory',18),(171,'Matrices & Determinants',18),(172,'Number Theory',18);
/*!40000 ALTER TABLE `topics` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tutor_payments`
--

DROP TABLE IF EXISTS `tutor_payments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tutor_payments` (
  `id` int NOT NULL AUTO_INCREMENT,
  `session_id` int DEFAULT NULL,
  `razorpay_order_id` varchar(100) DEFAULT NULL,
  `razorpay_payment_id` varchar(100) DEFAULT NULL,
  `amount` decimal(10,2) DEFAULT NULL,
  `status` enum('CREATED','PAID','FAILED') DEFAULT 'CREATED',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tutor_payments`
--

LOCK TABLES `tutor_payments` WRITE;
/*!40000 ALTER TABLE `tutor_payments` DISABLE KEYS */;
INSERT INTO `tutor_payments` VALUES (1,3,'order_S1GDE0lB3EhWdx',NULL,700.00,'CREATED','2026-01-08 04:57:41'),(2,4,'order_S1epGmNar52FYH','pay_S1eq56E4tTkJt1',700.00,'PAID','2026-01-09 05:02:23'),(3,17,'order_S2aXhhSNZ1PQsn','pay_S2aYCX7lGhthkS',700.00,'PAID','2026-01-11 13:29:59'),(4,19,'order_S2dUDzRBCieG2z','pay_S2dV1vJ2GHgIXR',700.00,'PAID','2026-01-11 16:22:43'),(5,24,'order_S60JQaaEEQWpQ6','pay_S60KlchZ9yCnZm',400.00,'PAID','2026-01-20 04:39:44'),(6,25,'order_S61LzkkiWBEmKW','pay_S61MdejAwGS7Th',600.00,'PAID','2026-01-20 05:40:53'),(7,26,'order_S6PsxU3h3CCKST','pay_S6PtXgh4MG0qKl',600.00,'PAID','2026-01-21 05:40:45'),(8,29,'order_S6zc8Y0PDOoYno','pay_S6zjKQcZB2Jz3K',400.00,'PAID','2026-01-22 16:37:51'),(9,30,'order_S9Z7NPfaAezMPk','pay_S9Z7nNlPH2vTlc',300.00,'PAID','2026-01-29 04:39:23'),(10,31,'order_S9ZqBwL4HdnQ3n','pay_S9ZqhopfySkTOf',200.00,'PAID','2026-01-29 05:21:49');
/*!40000 ALTER TABLE `tutor_payments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tutor_subjects`
--

DROP TABLE IF EXISTS `tutor_subjects`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tutor_subjects` (
  `tutor_id` binary(16) NOT NULL,
  `subject_id` int NOT NULL,
  `hourly_rate` int NOT NULL,
  PRIMARY KEY (`tutor_id`,`subject_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tutor_subjects`
--

LOCK TABLES `tutor_subjects` WRITE;
/*!40000 ALTER TABLE `tutor_subjects` DISABLE KEYS */;
INSERT INTO `tutor_subjects` VALUES (_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',1,350),(_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',2,400),(_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',4,600),(_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡',13,300),(_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',9,300),(_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',14,150),(_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',16,200),(_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',17,200),(_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡',18,200);
/*!40000 ALTER TABLE `tutor_subjects` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tutordata`
--

DROP TABLE IF EXISTS `tutordata`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tutordata` (
  `tutorid` binary(16) NOT NULL,
  `tutorname` varchar(100) DEFAULT NULL,
  `tutoremail` varchar(100) DEFAULT NULL,
  `tutorpassword` varbinary(255) DEFAULT NULL,
  `qualification` varchar(150) DEFAULT NULL,
  `experience` int DEFAULT NULL,
  `profile_pic` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`tutorid`),
  UNIQUE KEY `tutoremail` (`tutoremail`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tutordata`
--

LOCK TABLES `tutordata` WRITE;
/*!40000 ALTER TABLE `tutordata` DISABLE KEYS */;
INSERT INTO `tutordata` VALUES (_binary '\„xr(\Á˚\á\œ\0!\Ãb\Û¡','Anvitha Dasari','abdulsameera790@gmail.com',_binary '$2b$12$NbN8twMB6sz9NzPizAL5JOa0gqs3YF/8UKJ02XcAisR0QGLU5YBE.','B.Tech',3,'default.jpg'),(_binary '¸>æ\ÍN\çï\0!\Ãb\Û¡','Ameera Abdul','ameeraabdulameeraabdul@gmail.com',_binary '$2b$12$icAOLLzrlaKmqDp7Ta1E6.jBlkGGnbIdHmpq.qMNBV4PkFSoLwn/u','MSc(Applied Maths)',2,'default.jpg');
/*!40000 ALTER TABLE `tutordata` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-01-29 11:33:21
