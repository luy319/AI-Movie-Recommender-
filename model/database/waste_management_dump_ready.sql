/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-12.3.2-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: wastemanagementdb
-- ------------------------------------------------------
-- Server version	12.3.2-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Current Database: `wastemanagementdb`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `wastemanagementdb` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci */;

USE `wastemanagementdb`;

--
-- Table structure for table `collectionroute`
--

DROP TABLE IF EXISTS `collectionroute`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `collectionroute` (
  `RouteID` int(11) NOT NULL AUTO_INCREMENT,
  `RouteName` varchar(50) NOT NULL,
  `AreaCovered` varchar(100) NOT NULL,
  `CollectionDay` varchar(20) NOT NULL,
  `CenterID` int(11) NOT NULL,
  PRIMARY KEY (`RouteID`),
  KEY `CenterID` (`CenterID`),
  KEY `idx_route_name` (`RouteName`),
  CONSTRAINT `fk_recycling_center` FOREIGN KEY (`CenterID`) REFERENCES `recyclingcenter` (`CenterID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `collectionroute`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `collectionroute` WRITE;
/*!40000 ALTER TABLE `collectionroute` DISABLE KEYS */;
INSERT INTO `collectionroute` VALUES
(1,'Airport Residential Route','Airport Residential & Dzorwulu','Monday',3),
(2,'Osu East Route','Osu & Danquah Circle','Tuesday',3),
(3,'Tema Community 1 Route','Tema C1 & Market Area','Wednesday',1),
(4,'East Legon Route','East Legon & Boundary Road','Thursday',2),
(5,'Madina Zongo Route','Madina Market & Zongo Area','Friday',7),
(6,'Dansoman Control Route','Dansoman & Exhibition Area','Monday',13),
(7,'Spintex Road Route','Spintex Road & Coastal Estate','Tuesday',14),
(8,'Cantonments Route','Cantonments & Switchback Road','Wednesday',19),
(9,'Labone Green Route','Labone & Nyaniba Estates','Thursday',20),
(10,'Roman Ridge Route','Roman Ridge Residential Area','Friday',3),
(11,'Dzorwulu Central Route','Dzorwulu & West Airport','Monday',3),
(12,'Achimota Mile 7 Route','Achimota & Mile 7 Area','Tuesday',5),
(13,'Dome Pillar 2 Route','Dome & Christian Village','Wednesday',17),
(14,'Adenta Housing Route','Adenta & SSNIT Flats','Thursday',2),
(15,'Haatso West Route','Haatso & Agbogba Area','Friday',6),
(16,'Kwashieman Route','Kwashieman & Santa Maria','Monday',18),
(17,'Abelemkpe Route','Abelemkpe & Lincoln School Area','Tuesday',3),
(18,'Sakumono Estates Route','Sakumono & Celebrity Golf Course','Wednesday',4),
(19,'Teshie Nungua Route','Teshie & Nungua Estates','Thursday',15),
(20,'Kasoa Tollbooth Route','Kasoa Barrier & Galilea','Friday',11);
/*!40000 ALTER TABLE `collectionroute` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `complaint`
--

DROP TABLE IF EXISTS `complaint`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `complaint` (
  `ComplaintID` int(11) NOT NULL AUTO_INCREMENT,
  `HouseholdID` int(11) NOT NULL,
  `ComplaintDate` date NOT NULL,
  `ComplaintType` varchar(50) NOT NULL,
  `Description` text DEFAULT NULL,
  `Status` varchar(20) DEFAULT 'Pending',
  PRIMARY KEY (`ComplaintID`),
  KEY `HouseholdID` (`HouseholdID`),
  KEY `idx_complaint_status` (`Status`),
  CONSTRAINT `fk_complaint_household` FOREIGN KEY (`HouseholdID`) REFERENCES `household` (`HouseholdID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `complaint`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `complaint` WRITE;
/*!40000 ALTER TABLE `complaint` DISABLE KEYS */;
INSERT INTO `complaint` VALUES
(1,1,'2026-08-01','Damaged Bin','Wheel cracked during automated truck lift.','Resolved'),
(2,2,'2026-08-01','Missed Collection','Waste bin was not emptied on scheduled Tuesday pickup.','Pending'),
(3,3,'2026-08-02','Bin Overflow','Excess waste accumulating due to delayed route.','In Progress'),
(4,4,'2026-08-02','Late Pickup','Collection truck arrived 5 hours behind schedule.','Resolved'),
(5,5,'2026-08-03','Spillover','Trash spilled on pavement during manual emptying.','In Progress'),
(6,6,'2026-08-03','Missed Collection','Entire street bypassed on Monday morning route.','Pending'),
(7,7,'2026-08-04','Damaged Bin','Lid broken off by collection crew.','Pending'),
(8,8,'2026-08-04','Late Pickup','Pickup executed after evening operational hours.','Resolved'),
(9,9,'2026-08-05','Bin Overflow','Commercial waste bin full before scheduled day.','In Progress'),
(10,10,'2026-08-05','Missed Collection','Scheduled Friday pick-up skipped entirely.','Pending'),
(11,11,'2026-08-06','Spillover','Liquid waste leaking from truck compaction unit.','Resolved'),
(12,12,'2026-08-06','Damaged Bin','Bin handle snapped off during collection.','In Progress'),
(13,13,'2026-08-07','Missed Collection','Bin left unemptied at Christian Village depot.','Pending'),
(14,14,'2026-08-07','Late Pickup','Truck arrived early morning instead of afternoon.','Resolved'),
(15,15,'2026-08-08','Bin Overflow','Recycling bin overflowing with mixed paper.','Pending'),
(16,16,'2026-08-08','Missed Collection','Street blocked by parked vehicles, bin skipped.','In Progress'),
(17,17,'2026-08-09','Damaged Bin','Base of plastic bin fractured.','Resolved'),
(18,18,'2026-08-09','Spillover','Plastic bags fell out of truck hopper onto road.','Pending'),
(19,19,'2026-08-10','Missed Collection','Holiday schedule delay caused skipped collection.','In Progress'),
(20,20,'2026-08-10','Late Pickup','Route delayed due to traffic near Kasoa barrier.','Pending');
/*!40000 ALTER TABLE `complaint` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `employee`
--

DROP TABLE IF EXISTS `employee`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee` (
  `EmployeeID` int(11) NOT NULL AUTO_INCREMENT,
  `FirstName` varchar(50) NOT NULL,
  `LastName` varchar(50) NOT NULL,
  `PhoneNumber` varchar(20) DEFAULT NULL,
  `Email` varchar(100) DEFAULT NULL,
  `Position` varchar(30) NOT NULL,
  `HireDate` date NOT NULL,
  PRIMARY KEY (`EmployeeID`),
  UNIQUE KEY `PhoneNumber` (`PhoneNumber`),
  UNIQUE KEY `Email` (`Email`),
  KEY `idx_employee_name` (`LastName`),
  KEY `idx_employee_lastname` (`LastName`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `employee` WRITE;
/*!40000 ALTER TABLE `employee` DISABLE KEYS */;
INSERT INTO `employee` VALUES
(1,'Kwame','Mensah','0244100001','kmensah@waste.gov.gh','Senior Driver','2021-03-15'),
(2,'Kofi','Annan','0208100002','kannan@waste.gov.gh','Route Supervisor','2019-07-01'),
(3,'Ama','Osei','0553100003','aosei@waste.gov.gh','Operations Officer','2022-01-10'),
(4,'Yaw','Boateng','0277100004','yboateng@waste.gov.gh','Collection Driver','2023-05-20'),
(5,'Abena','Agyapong','0243100005','aagyapong@waste.gov.gh','Customer Service Rep','2024-02-01'),
(6,'Kweku','Quartey','0201100006','kquartey@waste.gov.gh','Collection Driver','2020-11-12'),
(7,'Akua','Appiah','0544100007','aappiah@waste.gov.gh','Disparity Inspector','2021-08-19'),
(8,'Yaa','Koomson','0278100008','ykoomson@waste.gov.gh','Route Supervisor','2018-04-05'),
(9,'Kwadwo','Addo','0249100009','kaddo@waste.gov.gh','Collection Driver','2022-09-30'),
(10,'Afia','Tetteh','0205100010','atetteh@waste.gov.gh','Data Entry Clerk','2023-10-15'),
(11,'Kwasi','Owusu','0556100011','kowusu@waste.gov.gh','Senior Driver','2017-02-28'),
(12,'Akosua','Asante','0271100012','aasante@waste.gov.gh','Recycling Operator','2021-06-14'),
(13,'Kobina','Amoah','0242100013','kamoah@waste.gov.gh','Collection Driver','2023-01-09'),
(14,'Adwoa','Frimpong','0203100014','afrimpong@waste.gov.gh','Customer Service Rep','2024-04-18'),
(15,'Ekow','Sarpong','0547100015','esarpong@waste.gov.gh','Collection Driver','2022-03-22'),
(16,'Araba','Baffoe','0275100016','abaffoe@waste.gov.gh','Operations Assistant','2023-07-11'),
(17,'Fiifi','Gyamfi','0246100017','fgyamfi@waste.gov.gh','Collection Driver','2020-05-04'),
(18,'Baaba','Adu','0209100018','badu@waste.gov.gh','Recycling Operator','2019-12-01'),
(19,'Kojo','Agyeman','0558100019','kagyeman@waste.gov.gh','Senior Driver','2018-09-17'),
(20,'Efua','Darko','0270100020','edarko@waste.gov.gh','Route Inspector','2022-11-25');
/*!40000 ALTER TABLE `employee` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `employeeassignment`
--

DROP TABLE IF EXISTS `employeeassignment`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `employeeassignment` (
  `AssignmentID` int(11) NOT NULL AUTO_INCREMENT,
  `EmployeeID` int(11) DEFAULT NULL,
  `RouteID` int(11) DEFAULT NULL,
  `AssignmentDate` date DEFAULT NULL,
  PRIMARY KEY (`AssignmentID`),
  KEY `EmployeeID` (`EmployeeID`),
  KEY `RouteID` (`RouteID`),
  CONSTRAINT `fk_employee` FOREIGN KEY (`EmployeeID`) REFERENCES `employee` (`EmployeeID`),
  CONSTRAINT `fk_employee_route` FOREIGN KEY (`RouteID`) REFERENCES `collectionroute` (`RouteID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employeeassignment`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `employeeassignment` WRITE;
/*!40000 ALTER TABLE `employeeassignment` DISABLE KEYS */;
INSERT INTO `employeeassignment` VALUES
(1,1,1,'2026-08-10'),
(2,2,2,'2026-08-10'),
(3,3,3,'2026-08-10'),
(4,4,4,'2026-08-10'),
(5,5,5,'2026-08-10'),
(6,6,6,'2026-08-10'),
(7,7,7,'2026-08-10'),
(8,8,8,'2026-08-10'),
(9,9,9,'2026-08-10'),
(10,10,10,'2026-08-10'),
(11,11,11,'2026-08-11'),
(12,12,12,'2026-08-11'),
(13,13,13,'2026-08-11'),
(14,14,14,'2026-08-11'),
(15,15,15,'2026-08-11'),
(16,16,16,'2026-08-11'),
(17,17,17,'2026-08-11'),
(18,18,18,'2026-08-11'),
(19,19,19,'2026-08-11'),
(20,20,20,'2026-08-11');
/*!40000 ALTER TABLE `employeeassignment` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `household`
--

DROP TABLE IF EXISTS `household`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `household` (
  `HouseholdID` int(11) NOT NULL AUTO_INCREMENT,
  `HouseholdName` varchar(100) DEFAULT NULL,
  `Address` varchar(150) DEFAULT NULL,
  `PhoneNumber` varchar(20) DEFAULT NULL,
  `NumberOfResidents` int(11) NOT NULL,
  `RouteId` int(11) NOT NULL,
  PRIMARY KEY (`HouseholdID`),
  KEY `RouteId` (`RouteId`),
  KEY `idx_household_name` (`HouseholdName`),
  CONSTRAINT `fk_route_collection` FOREIGN KEY (`RouteId`) REFERENCES `collectionroute` (`RouteID`),
  CONSTRAINT `chk_residents` CHECK (`NumberOfResidents` > 0)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `household`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `household` WRITE;
/*!40000 ALTER TABLE `household` DISABLE KEYS */;
INSERT INTO `household` VALUES
(1,'The Quartey House','House No. 14, Cedar Avenue, Airport Residential','0202000001',5,1),
(2,'Appiah Family Residence','Plot 45, Ring Road East, Osu','0202000002',4,2),
(3,'Koomson Villa','House No. C1/40, Community 1, Tema','0202000003',6,3),
(4,'The Addo Household','No. 8 Mensah Sarbah Street, East Legon','0202000004',3,4),
(5,'Tetteh Compound','House No. M/12, Zongo Street, Madina','0202000005',8,5),
(6,'Owusu House','Plot 12, Exhibition Road, Dansoman','0202000006',4,6),
(7,'Asante Lodge','House No. 89, Spintex Road','0202000007',5,7),
(8,'Amoah Residence','No. 3 Switchback Road, Cantonments','0202000008',2,8),
(9,'Frimpong Villa','Plot 14, Nyaniba Estates, Labone','0202000009',6,9),
(10,'Sarpong House','House No. 5, Roman Ridge','0202000010',4,10),
(11,'Baffoe Compound','Plot 22, Dzorwulu Highway','0202000011',7,11),
(12,'Gyamfi Residence','House No. M7/18, Achimota','0202000012',5,12),
(13,'Adu Villa','Plot 9, Pillar 2, Dome','0202000013',3,13),
(14,'Agyeman House','House No. A/45, SSNIT Flats, Adenta','0202000014',4,14),
(15,'Darko Compound','Plot 31, Haatso Main Road','0202000015',6,15),
(16,'Mensah Lodge','House No. K/88, Kwashieman','0202000016',5,16),
(17,'Annan Residence','Plot 11, Lincoln Street, Abelemkpe','0202000017',3,17),
(18,'Osei Villa','House No. S/14, Sakumono','0202000018',4,18),
(19,'Boateng House','Plot 6, Teshie First Junction','0202000019',8,19),
(20,'Agyapong Compound','House No. K/20, Old Barrier, Kasoa','0202000020',6,20);
/*!40000 ALTER TABLE `household` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `recyclingcenter`
--

DROP TABLE IF EXISTS `recyclingcenter`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `recyclingcenter` (
  `CenterID` int(11) NOT NULL AUTO_INCREMENT,
  `CenterName` varchar(100) NOT NULL,
  `Address` varchar(150) NOT NULL,
  `PhoneNumber` varchar(20) DEFAULT NULL,
  `OperatingHours` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`CenterID`),
  UNIQUE KEY `uq_centerphone` (`PhoneNumber`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `recyclingcenter`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `recyclingcenter` WRITE;
/*!40000 ALTER TABLE `recyclingcenter` DISABLE KEYS */;
INSERT INTO `recyclingcenter` VALUES
(1,'Kpone Integrated Waste Facility','Kpone Industrial Area, Tema','0302987001','06:00 - 18:00'),
(2,'Accra Compost Plant (ACARP)','Adjen Kotoku, Ga West','0302123002','07:00 - 17:00'),
(3,'Zoompak Transfer Station','Achimota, Accra','0302555003','06:00 - 20:00'),
(4,'Tema Material Recovery Center','Community 12, Tema','0302777004','07:00 - 18:00'),
(5,'Achimota Recycling Hub','Near Old Station, Achimota','0302888005','08:00 - 17:00'),
(6,'Ga East Waste Station','Abokobi Road, Ga East','0302444006','06:00 - 18:00'),
(7,'Madina Recycling Depot','Redco Flats, Madina','0302333007','07:00 - 19:00'),
(8,'Abloradjei Recovery Center','Abloradjei Junction','0302222008','08:00 - 16:00'),
(9,'Amasaman Processing Plant','Off Nsawam Road, Amasaman','0302111009','06:00 - 18:00'),
(10,'Weija Waste Reclamation Facility','SCC Junction, Weija','0302999010','07:00 - 17:00'),
(11,'Kasoa Regional Recycling Depot','Old Barrier, Kasoa','0302888011','06:00 - 18:00'),
(12,'Adabraka Recovery Center','Official Town, Adabraka','0302777012','08:00 - 17:00'),
(13,'Dansoman Eco Station','Keep Fit Club Road, Dansoman','0302666013','07:00 - 18:00'),
(14,'Spintex Material Recovery Yard','Coastal Estate, Spintex','0302555014','06:00 - 19:00'),
(15,'Teshie Recycling Center','First Junction, Teshie','0302444015','07:00 - 17:00'),
(16,'Nungua Recovery Hub','Nungua Barrier, Nungua','0302333016','08:00 - 18:00'),
(17,'Dome Sorting Center','Pillar 2, Dome','0302222017','06:00 - 18:00'),
(18,'Lapaz Recycling Station','Nii Boi Town Road, Lapaz','0302111018','07:00 - 17:00'),
(19,'Cantonments Eco Depot','Rangoon Lane, Cantonments','0302999019','08:00 - 16:00'),
(20,'Labadi Resource Recovery','Tse Addo, Labadi','0302888020','06:00 - 18:00');
/*!40000 ALTER TABLE `recyclingcenter` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_unicode_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER trg_PreventRecyclingCenterDeletion
BEFORE DELETE ON RecyclingCenter
FOR EACH ROW
BEGIN
    DECLARE v_RouteCount INT;

    SELECT COUNT(*) INTO v_RouteCount
    FROM CollectionRoute
    WHERE CenterID = OLD.CenterID;

    IF v_RouteCount > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Business Rule Violation: Cannot delete a Recycling Center that has assigned Collection Routes.';
    END IF;
END 
*/;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `recyclingdelivery`
--

DROP TABLE IF EXISTS `recyclingdelivery`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `recyclingdelivery` (
  `DeliveryID` int(11) NOT NULL AUTO_INCREMENT,
  `TruckID` int(11) DEFAULT NULL,
  `CenterID` int(11) DEFAULT NULL,
  `DeliveryDate` date DEFAULT NULL,
  `WasteWeight` decimal(8,2) DEFAULT NULL,
  PRIMARY KEY (`DeliveryID`),
  KEY `TruckID` (`TruckID`),
  KEY `CenterID` (`CenterID`),
  CONSTRAINT `fk_truck` FOREIGN KEY (`TruckID`) REFERENCES `truck` (`TruckID`),
  CONSTRAINT `fk_waste_center` FOREIGN KEY (`CenterID`) REFERENCES `recyclingcenter` (`CenterID`),
  CONSTRAINT `chk_weight` CHECK (`WasteWeight` > 0)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `recyclingdelivery`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `recyclingdelivery` WRITE;
/*!40000 ALTER TABLE `recyclingdelivery` DISABLE KEYS */;
INSERT INTO `recyclingdelivery` VALUES
(1,1,1,'2026-08-10',450.50),
(2,2,2,'2026-08-10',320.00),
(3,4,3,'2026-08-10',610.25),
(4,5,4,'2026-08-10',512.80),
(5,6,5,'2026-08-10',280.40),
(6,8,6,'2026-08-10',410.00),
(7,9,7,'2026-08-10',590.15),
(8,10,8,'2026-08-10',345.60),
(9,12,9,'2026-08-10',480.90),
(10,13,10,'2026-08-10',525.00),
(11,15,11,'2026-08-11',390.75),
(12,16,12,'2026-08-11',430.30),
(13,17,13,'2026-08-11',650.00),
(14,18,14,'2026-08-11',510.45),
(15,19,15,'2026-08-11',295.20),
(16,20,16,'2026-08-11',380.00),
(17,1,17,'2026-08-11',475.60),
(18,2,18,'2026-08-11',530.10),
(19,4,19,'2026-08-11',620.80),
(20,5,20,'2026-08-11',405.00);
/*!40000 ALTER TABLE `recyclingdelivery` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_unicode_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER trg_CheckTruckStatusBeforeDelivery
BEFORE INSERT ON RecyclingDelivery
FOR EACH ROW
BEGIN
    DECLARE v_Status VARCHAR(50);

    SELECT Status INTO v_Status
    FROM Truck
    WHERE TruckID = NEW.TruckID;

    IF v_Status = 'Maintenance' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Business Rule Violation: Cannot record a recycling delivery for a truck under Maintenance.';
    END IF;
END 
*/;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_unicode_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER trg_ValidateWasteWeight
BEFORE INSERT ON RecyclingDelivery
FOR EACH ROW
BEGIN
    IF NEW.WasteWeight < 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Business Rule Violation: Waste weight cannot be negative.';
    END IF;
END 
*/;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `routeassignment`
--

DROP TABLE IF EXISTS `routeassignment`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `routeassignment` (
  `RouteAssignmentID` int(11) NOT NULL AUTO_INCREMENT,
  `TruckID` int(11) DEFAULT NULL,
  `RouteID` int(11) DEFAULT NULL,
  `AssignmentDate` date DEFAULT NULL,
  PRIMARY KEY (`RouteAssignmentID`),
  KEY `RouteID` (`RouteID`),
  KEY `TruckID` (`TruckID`),
  CONSTRAINT `fk_route` FOREIGN KEY (`RouteID`) REFERENCES `collectionroute` (`RouteID`),
  CONSTRAINT `fk_collection_truck` FOREIGN KEY (`TruckID`) REFERENCES `truck` (`TruckID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `routeassignment`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `routeassignment` WRITE;
/*!40000 ALTER TABLE `routeassignment` DISABLE KEYS */;
INSERT INTO `routeassignment` VALUES
(1,1,1,'2026-08-10'),
(2,2,2,'2026-08-10'),
(3,4,3,'2026-08-10'),
(4,5,4,'2026-08-10'),
(5,6,5,'2026-08-10'),
(6,8,6,'2026-08-10'),
(7,9,7,'2026-08-10'),
(8,10,8,'2026-08-10'),
(9,12,9,'2026-08-10'),
(10,13,10,'2026-08-10'),
(11,15,11,'2026-08-11'),
(12,16,12,'2026-08-11'),
(13,17,13,'2026-08-11'),
(14,18,14,'2026-08-11'),
(15,19,15,'2026-08-11'),
(16,20,16,'2026-08-11'),
(17,1,17,'2026-08-11'),
(18,2,18,'2026-08-11'),
(19,4,19,'2026-08-11'),
(20,5,20,'2026-08-11');
/*!40000 ALTER TABLE `routeassignment` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Table structure for table `truck`
--

DROP TABLE IF EXISTS `truck`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `truck` (
  `TruckID` int(11) NOT NULL AUTO_INCREMENT,
  `RegistrationNumber` varchar(20) NOT NULL,
  `Capacity` decimal(6,2) NOT NULL,
  `Status` varchar(20) DEFAULT 'Available',
  PRIMARY KEY (`TruckID`),
  UNIQUE KEY `RegistrationNumber` (`RegistrationNumber`),
  CONSTRAINT `chk_capacity` CHECK (`Capacity` > 0)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `truck`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `truck` WRITE;
/*!40000 ALTER TABLE `truck` DISABLE KEYS */;
INSERT INTO `truck` VALUES
(1,'GE-4582-21',15.50,'Active'),
(2,'GT-8901-22',12.00,'Active'),
(3,'GW-1234-20',18.00,'Maintenance'),
(4,'GN-5678-23',10.00,'Active'),
(5,'GX-9012-21',14.50,'Active'),
(6,'GS-3456-22',16.00,'Active'),
(7,'GR-7890-20',20.00,'Maintenance'),
(8,'GM-2345-23',11.50,'Active'),
(9,'GE-6789-21',13.00,'Active'),
(10,'GT-0123-22',15.00,'Active'),
(11,'GW-4567-20',17.50,'Decommissioned'),
(12,'GN-8901-23',12.50,'Active'),
(13,'GX-2345-21',19.00,'Active'),
(14,'GS-6789-22',14.00,'Maintenance'),
(15,'GR-0123-20',16.50,'Active'),
(16,'GM-4567-23',10.50,'Active'),
(17,'GE-8901-21',18.50,'Active'),
(18,'GT-2345-22',13.50,'Active'),
(19,'GW-6789-20',15.00,'Active'),
(20,'GN-0123-23',12.00,'Active');
/*!40000 ALTER TABLE `truck` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;

--
-- Temporary table structure for view `vw_centerwastetonnage`
--

DROP TABLE IF EXISTS `vw_centerwastetonnage`;
/*!50001 DROP VIEW IF EXISTS `vw_centerwastetonnage`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
/*!50001 CREATE VIEW `vw_centerwastetonnage` AS SELECT
 NULL AS `CenterID`,
 NULL AS `CenterName`,
 NULL AS `Address`,
 NULL AS `TotalWasteCollected`,
 NULL AS `TotalDeliveries` */;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `vw_fleetstatusoverview`
--

DROP TABLE IF EXISTS `vw_fleetstatusoverview`;
/*!50001 DROP VIEW IF EXISTS `vw_fleetstatusoverview`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
/*!50001 CREATE VIEW `vw_fleetstatusoverview` AS SELECT
 NULL AS `TruckID`,
 NULL AS `RegistrationNumber`,
 NULL AS `Capacity`,
 NULL AS `Status`,
 NULL AS `OperationalState` */;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `vw_householdcomplaintscorecard`
--

DROP TABLE IF EXISTS `vw_householdcomplaintscorecard`;
/*!50001 DROP VIEW IF EXISTS `vw_householdcomplaintscorecard`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
/*!50001 CREATE VIEW `vw_householdcomplaintscorecard` AS SELECT
 NULL AS `HouseholdID`,
 NULL AS `HouseholdName`,
 NULL AS `Address`,
 NULL AS `RouteName`,
 NULL AS `TotalComplaintsLogged` */;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `vw_routeoperationalsummary`
--

DROP TABLE IF EXISTS `vw_routeoperationalsummary`;
/*!50001 DROP VIEW IF EXISTS `vw_routeoperationalsummary`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
/*!50001 CREATE VIEW `vw_routeoperationalsummary` AS SELECT
 NULL AS `RouteID`,
 NULL AS `RouteName`,
 NULL AS `AreaCovered`,
 NULL AS `CollectionDay`,
 NULL AS `CenterName`,
 NULL AS `TotalHouseholds` */;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `vw_unresolvedcomplaints`
--

DROP TABLE IF EXISTS `vw_unresolvedcomplaints`;
/*!50001 DROP VIEW IF EXISTS `vw_unresolvedcomplaints`*/;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
/*!50001 CREATE VIEW `vw_unresolvedcomplaints` AS SELECT
 NULL AS `ComplaintID`,
 NULL AS `HouseholdID`,
 NULL AS `HouseholdName`,
 NULL AS `Address`,
 NULL AS `PhoneNumber`,
 NULL AS `ComplaintType`,
 NULL AS `Description`,
 NULL AS `ComplaintDate`,
 NULL AS `DaysPending` */;
SET character_set_client = @saved_cs_client;

--
-- Current Database: `wastemanagementdb`
--

USE `wastemanagementdb`;

--
-- Final view structure for view `vw_centerwastetonnage`
--

/*!50001 DROP VIEW IF EXISTS `vw_centerwastetonnage`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_unicode_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_centerwastetonnage` AS select `rc`.`CenterID` AS `CenterID`,`rc`.`CenterName` AS `CenterName`,`rc`.`Address` AS `Address`,sum(`rd`.`WasteWeight`) AS `TotalWasteCollected`,count(`rd`.`DeliveryID`) AS `TotalDeliveries` from (`recyclingcenter` `rc` left join `recyclingdelivery` `rd` on(`rc`.`CenterID` = `rd`.`CenterID`)) group by `rc`.`CenterID`,`rc`.`CenterName`,`rc`.`Address` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_fleetstatusoverview`
--

/*!50001 DROP VIEW IF EXISTS `vw_fleetstatusoverview`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_unicode_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_fleetstatusoverview` AS select `truck`.`TruckID` AS `TruckID`,`truck`.`RegistrationNumber` AS `RegistrationNumber`,`truck`.`Capacity` AS `Capacity`,`truck`.`Status` AS `Status`,case when `truck`.`Status` = 'Active' then 'Available for Route' when `truck`.`Status` = 'Maintenance' then 'In Service / Repair' else 'Unavailable' end AS `OperationalState` from `truck` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_householdcomplaintscorecard`
--

/*!50001 DROP VIEW IF EXISTS `vw_householdcomplaintscorecard`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_unicode_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_householdcomplaintscorecard` AS select `h`.`HouseholdID` AS `HouseholdID`,`h`.`HouseholdName` AS `HouseholdName`,`h`.`Address` AS `Address`,`cr`.`RouteName` AS `RouteName`,count(`c`.`ComplaintID`) AS `TotalComplaintsLogged` from ((`household` `h` left join `collectionroute` `cr` on(`h`.`RouteId` = `cr`.`RouteID`)) left join `complaint` `c` on(`h`.`HouseholdID` = `c`.`HouseholdID`)) group by `h`.`HouseholdID`,`h`.`HouseholdName`,`h`.`Address`,`cr`.`RouteName` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_routeoperationalsummary`
--

/*!50001 DROP VIEW IF EXISTS `vw_routeoperationalsummary`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_unicode_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_routeoperationalsummary` AS select `cr`.`RouteID` AS `RouteID`,`cr`.`RouteName` AS `RouteName`,`cr`.`AreaCovered` AS `AreaCovered`,`cr`.`CollectionDay` AS `CollectionDay`,`rc`.`CenterName` AS `CenterName`,count(distinct `h`.`HouseholdID`) AS `TotalHouseholds` from ((`collectionroute` `cr` left join `recyclingcenter` `rc` on(`cr`.`CenterID` = `rc`.`CenterID`)) left join `household` `h` on(`cr`.`RouteID` = `h`.`RouteId`)) group by `cr`.`RouteID`,`cr`.`RouteName`,`cr`.`AreaCovered`,`cr`.`CollectionDay`,`rc`.`CenterName` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_unresolvedcomplaints`
--

/*!50001 DROP VIEW IF EXISTS `vw_unresolvedcomplaints`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_unicode_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_unresolvedcomplaints` AS select `c`.`ComplaintID` AS `ComplaintID`,`c`.`HouseholdID` AS `HouseholdID`,`h`.`HouseholdName` AS `HouseholdName`,`h`.`Address` AS `Address`,`h`.`PhoneNumber` AS `PhoneNumber`,`c`.`ComplaintType` AS `ComplaintType`,`c`.`Description` AS `Description`,`c`.`ComplaintDate` AS `ComplaintDate`,to_days(curdate()) - to_days(`c`.`ComplaintDate`) AS `DaysPending` from (`complaint` `c` join `household` `h` on(`c`.`HouseholdID` = `h`.`HouseholdID`)) where `c`.`Status` in ('Pending','In Progress','Open') */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-08-13 10:03:04
