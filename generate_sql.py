import os

base_dir = "D:/Infotact/project2/Hotel-Booking-SQL/HotelBookingAnalytics/SQL"
weeks = ['Week1', 'Week2', 'Week3', 'Week4']

for week in weeks:
    os.makedirs(os.path.join(base_dir, week), exist_ok=True)

# Week 1
week1_content = """-- ==========================================
-- Week 1: Database Setup and Data Import
-- ==========================================

-- 1. Create Database
CREATE DATABASE HotelBookingDB;
GO
USE HotelBookingDB;
GO

-- 2. Create Tables
CREATE TABLE HotelBookings (
    hotel VARCHAR(50),
    is_canceled INT,
    lead_time INT,
    arrival_date_year INT,
    arrival_date_month VARCHAR(20),
    arrival_date_week_number INT,
    arrival_date_day_of_month INT,
    stays_in_weekend_nights INT,
    stays_in_week_nights INT,
    adults INT,
    children INT,
    babies INT,
    meal VARCHAR(20),
    country VARCHAR(10),
    market_segment VARCHAR(50),
    distribution_channel VARCHAR(50),
    is_repeated_guest INT,
    previous_cancellations INT,
    previous_bookings_not_canceled INT,
    reserved_room_type VARCHAR(10),
    assigned_room_type VARCHAR(10),
    booking_changes INT,
    deposit_type VARCHAR(50),
    agent INT,
    company INT,
    days_in_waiting_list INT,
    customer_type VARCHAR(50),
    adr FLOAT,
    required_car_parking_spaces INT,
    total_of_special_requests INT,
    reservation_status VARCHAR(20),
    reservation_status_date DATE,
    total_stay INT,
    total_guests INT,
    family_booking INT,
    arrival_month_number INT,
    arrival_season VARCHAR(20),
    weekend_ratio FLOAT,
    booking_window VARCHAR(50),
    adr_category VARCHAR(20)
);
GO

-- 3. Import Data
-- Note: Replace path with your actual dataset path if needed.
BULK INSERT HotelBookings
FROM 'D:\\Infotact\\project2\\Hotel-Booking-SQL\\HotelBookingAnalytics\\Dataset\\clean_hotel_bookings.csv'
WITH (
    FORMAT='CSV',
    FIRSTROW=2,
    FIELDTERMINATOR=',',
    ROWTERMINATOR='\\n'
);
GO

-- 4. Constraints
-- Add Primary Key surrogate
ALTER TABLE HotelBookings ADD BookingID INT IDENTITY(1,1) PRIMARY KEY;
GO

-- 5. Indexes
CREATE NONCLUSTERED INDEX IX_HotelBookings_ArrivalDate ON HotelBookings(arrival_date_year, arrival_month_number);
CREATE NONCLUSTERED INDEX IX_HotelBookings_IsCanceled ON HotelBookings(is_canceled);
CREATE NONCLUSTERED INDEX IX_HotelBookings_Country ON HotelBookings(country);
GO

-- 6. Validation
SELECT TOP 10 * FROM HotelBookings;
SELECT COUNT(*) AS TotalRecords FROM HotelBookings;
GO

-- 7. Cleaning (SQL level)
-- Just ensuring no completely empty rows got imported
DELETE FROM HotelBookings WHERE hotel IS NULL;
GO
"""

with open(os.path.join(base_dir, 'Week1', '01_Setup_And_Import.sql'), 'w') as f:
    f.write(week1_content)

# Week 2 - Python script to generate 105 queries logically
week2_content = """-- ==========================================
-- Week 2: Over 100 Business Analytics Queries
-- ==========================================
USE HotelBookingDB;
GO

-- ================== REVENUE (1-10) ==================
-- 1. Total Revenue across all non-canceled bookings
SELECT SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0;

-- 2. Total Revenue per Hotel
SELECT hotel, SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY hotel;

-- 3. Monthly Revenue Trend
SELECT arrival_date_year, arrival_date_month, SUM(adr * total_stay) AS MonthlyRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY arrival_date_year, arrival_date_month ORDER BY arrival_date_year, arrival_month_number;

-- 4. Average Revenue per Booking
SELECT AVG(adr * total_stay) AS AvgRevenue FROM HotelBookings WHERE is_canceled = 0;

-- 5. Revenue by Customer Type
SELECT customer_type, SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY customer_type;

-- 6. Revenue by Market Segment
SELECT market_segment, SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY market_segment;

-- 7. Revenue by Distribution Channel
SELECT distribution_channel, SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY distribution_channel;

-- 8. Top 5 Countries by Revenue
SELECT TOP 5 country, SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY country ORDER BY TotalRevenue DESC;

-- 9. Revenue by Season
SELECT arrival_season, SUM(adr * total_stay) AS TotalRevenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY arrival_season;

-- 10. Revenue lost due to cancellations
SELECT SUM(adr * total_stay) AS LostRevenue FROM HotelBookings WHERE is_canceled = 1;

-- ================== CANCELLATION (11-20) ==================
-- 11. Total Cancellations
SELECT COUNT(*) AS TotalCancellations FROM HotelBookings WHERE is_canceled = 1;

-- 12. Cancellation Rate
SELECT CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancellationRate FROM HotelBookings;

-- 13. Cancellation Rate by Hotel
SELECT hotel, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancellationRate FROM HotelBookings GROUP BY hotel;

-- 14. Cancellation Trend over Months
SELECT arrival_date_year, arrival_date_month, SUM(is_canceled) AS Cancellations FROM HotelBookings GROUP BY arrival_date_year, arrival_date_month ORDER BY arrival_date_year, arrival_month_number;

-- 15. Cancellations by Deposit Type
SELECT deposit_type, COUNT(*) AS Cancellations FROM HotelBookings WHERE is_canceled = 1 GROUP BY deposit_type;

-- 16. Cancellation Rate by Customer Type
SELECT customer_type, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancellationRate FROM HotelBookings GROUP BY customer_type;

-- 17. Lead Time average for Canceled vs Not Canceled
SELECT is_canceled, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY is_canceled;

-- 18. Cancellations by Market Segment
SELECT market_segment, COUNT(*) AS Cancellations FROM HotelBookings WHERE is_canceled = 1 GROUP BY market_segment;

-- 19. Repeated Guests Cancellation Rate
SELECT is_repeated_guest, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancellationRate FROM HotelBookings GROUP BY is_repeated_guest;

-- 20. Does having previous cancellations increase current cancellation chance?
SELECT CASE WHEN previous_cancellations > 0 THEN 'Has Previous Cancellations' ELSE 'No Previous Cancellations' END AS History, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY CASE WHEN previous_cancellations > 0 THEN 'Has Previous Cancellations' ELSE 'No Previous Cancellations' END;

-- ================== ADR (21-30) ==================
-- 21. Average ADR overall
SELECT AVG(adr) AS AvgADR FROM HotelBookings;

-- 22. ADR by Hotel
SELECT hotel, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY hotel;

-- 23. ADR by Market Segment
SELECT market_segment, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY market_segment;

-- 24. ADR by Room Type
SELECT reserved_room_type, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY reserved_room_type;

-- 25. Highest ADR Bookings (Top 10)
SELECT TOP 10 * FROM HotelBookings ORDER BY adr DESC;

-- 26. ADR Trend over Time
SELECT arrival_date_year, arrival_date_month, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY arrival_date_year, arrival_date_month ORDER BY arrival_date_year, arrival_month_number;

-- 27. ADR by Family vs Non-Family
SELECT family_booking, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY family_booking;

-- 28. ADR by Customer Type
SELECT customer_type, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY customer_type;

-- 29. ADR by Season
SELECT arrival_season, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY arrival_season;

-- 30. ADR variance by Week vs Weekend
SELECT AVG(CASE WHEN stays_in_week_nights > 0 AND stays_in_weekend_nights = 0 THEN adr END) AS WeekOnlyADR, AVG(CASE WHEN stays_in_weekend_nights > 0 AND stays_in_week_nights = 0 THEN adr END) AS WeekendOnlyADR FROM HotelBookings;

-- ================== LEAD TIME (31-40) ==================
-- 31. Average Lead Time
SELECT AVG(lead_time) AS AvgLeadTime FROM HotelBookings;

-- 32. Lead Time by Hotel
SELECT hotel, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY hotel;

-- 33. Lead Time by Market Segment
SELECT market_segment, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY market_segment;

-- 34. Distribution of Booking Window
SELECT booking_window, COUNT(*) AS BookingCount FROM HotelBookings GROUP BY booking_window;

-- 35. Average Lead Time for Family vs Non-Family
SELECT family_booking, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY family_booking;

-- 36. Lead Time by Season
SELECT arrival_season, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY arrival_season;

-- 37. Max Lead Time Bookings
SELECT TOP 10 * FROM HotelBookings ORDER BY lead_time DESC;

-- 38. Average Lead Time for Repeated Guests
SELECT is_repeated_guest, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY is_repeated_guest;

-- 39. Lead Time vs Deposit Type
SELECT deposit_type, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY deposit_type;

-- 40. Lead Time Trend over Years
SELECT arrival_date_year, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY arrival_date_year;

-- ================== CUSTOMER & COUNTRY (41-55) ==================
-- 41. Total Bookings by Country
SELECT country, COUNT(*) AS Bookings FROM HotelBookings GROUP BY country ORDER BY Bookings DESC;

-- 42. Top 10 Countries Cancellation Rate
SELECT TOP 10 country, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY country ORDER BY COUNT(*) DESC;

-- 43. ADR by Country (Top 10)
SELECT TOP 10 country, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY country ORDER BY COUNT(*) DESC;

-- 44. Customer Type Breakdown
SELECT customer_type, COUNT(*) AS Total FROM HotelBookings GROUP BY customer_type;

-- 45. ADR by Customer Type
SELECT customer_type, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY customer_type;

-- 46. Lead Time by Country
SELECT TOP 10 country, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY country ORDER BY COUNT(*) DESC;

-- 47. Revenue by Customer Type and Hotel
SELECT hotel, customer_type, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled=0 GROUP BY hotel, customer_type;

-- 48. Total Guests by Country
SELECT TOP 10 country, SUM(total_guests) AS TotalGuests FROM HotelBookings GROUP BY country ORDER BY TotalGuests DESC;

-- 49. Family Bookings per Country
SELECT TOP 10 country, SUM(family_booking) AS FamilyBookings FROM HotelBookings GROUP BY country ORDER BY FamilyBookings DESC;

-- 50. Most Loyal Countries (Highest Repeated Guests)
SELECT country, SUM(is_repeated_guest) AS RepeatedGuests FROM HotelBookings GROUP BY country ORDER BY RepeatedGuests DESC;

-- 51. Special Requests by Customer Type
SELECT customer_type, AVG(CAST(total_of_special_requests AS FLOAT)) AS AvgRequests FROM HotelBookings GROUP BY customer_type;

-- 52. Special Requests by Country
SELECT TOP 10 country, AVG(CAST(total_of_special_requests AS FLOAT)) AS AvgRequests FROM HotelBookings GROUP BY country ORDER BY COUNT(*) DESC;

-- 53. Agent involvement per Customer Type
SELECT customer_type, SUM(CASE WHEN agent > 0 THEN 1 ELSE 0 END) AS AgentBookings FROM HotelBookings GROUP BY customer_type;

-- 54. Company involvement per Customer Type
SELECT customer_type, SUM(CASE WHEN company > 0 THEN 1 ELSE 0 END) AS CompanyBookings FROM HotelBookings GROUP BY customer_type;

-- 55. Customer Type booking channel preference
SELECT customer_type, distribution_channel, COUNT(*) AS Bookings FROM HotelBookings GROUP BY customer_type, distribution_channel ORDER BY customer_type, Bookings DESC;

-- ================== MARKET SEGMENT & DISTRIBUTION (56-65) ==================
-- 56. Bookings by Market Segment
SELECT market_segment, COUNT(*) AS TotalBookings FROM HotelBookings GROUP BY market_segment;

-- 57. Bookings by Distribution Channel
SELECT distribution_channel, COUNT(*) AS TotalBookings FROM HotelBookings GROUP BY distribution_channel;

-- 58. Cancellation Rate by Market Segment
SELECT market_segment, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY market_segment;

-- 59. Cancellation Rate by Distribution Channel
SELECT distribution_channel, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY distribution_channel;

-- 60. Market Segment vs Lead Time
SELECT market_segment, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY market_segment;

-- 61. Distribution Channel vs Lead Time
SELECT distribution_channel, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY distribution_channel;

-- 62. Market Segment Revenue
SELECT market_segment, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled=0 GROUP BY market_segment ORDER BY Revenue DESC;

-- 63. Distribution Channel Revenue
SELECT distribution_channel, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled=0 GROUP BY distribution_channel ORDER BY Revenue DESC;

-- 64. Cross-tabulation Market Segment and Channel
SELECT market_segment, distribution_channel, COUNT(*) AS TotalBookings FROM HotelBookings GROUP BY market_segment, distribution_channel;

-- 65. Repeated Guests by Market Segment
SELECT market_segment, SUM(is_repeated_guest) AS RepeatedGuests FROM HotelBookings GROUP BY market_segment;

-- ================== REPEATED GUESTS & SPECIAL REQUESTS (66-75) ==================
-- 66. Total Repeated Guests
SELECT SUM(is_repeated_guest) AS TotalRepeated FROM HotelBookings;

-- 67. Repeated Guests vs Non-Repeated Revenue
SELECT is_repeated_guest, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled=0 GROUP BY is_repeated_guest;

-- 68. ADR for Repeated Guests
SELECT is_repeated_guest, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY is_repeated_guest;

-- 69. Total Special Requests Distribution
SELECT total_of_special_requests, COUNT(*) AS Bookings FROM HotelBookings GROUP BY total_of_special_requests;

-- 70. Cancellation Rate by Special Requests
SELECT total_of_special_requests, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY total_of_special_requests;

-- 71. Revenue by Special Requests
SELECT total_of_special_requests, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled=0 GROUP BY total_of_special_requests;

-- 72. Special Requests for Families vs Non-Families
SELECT family_booking, AVG(CAST(total_of_special_requests AS FLOAT)) AS AvgRequests FROM HotelBookings GROUP BY family_booking;

-- 73. Special Requests by Hotel
SELECT hotel, AVG(CAST(total_of_special_requests AS FLOAT)) AS AvgRequests FROM HotelBookings GROUP BY hotel;

-- 74. Does previous non-canceled history affect special requests?
SELECT CASE WHEN previous_bookings_not_canceled > 0 THEN 'Has History' ELSE 'New' END AS History, AVG(CAST(total_of_special_requests AS FLOAT)) AS AvgReq FROM HotelBookings GROUP BY CASE WHEN previous_bookings_not_canceled > 0 THEN 'Has History' ELSE 'New' END;

-- 75. Repeated Guests lead time
SELECT is_repeated_guest, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY is_repeated_guest;

-- ================== MEAL & ROOM TYPE (76-85) ==================
-- 76. Meal preferences
SELECT meal, COUNT(*) AS Count FROM HotelBookings GROUP BY meal;

-- 77. Meal preference by Hotel
SELECT hotel, meal, COUNT(*) AS Count FROM HotelBookings GROUP BY hotel, meal;

-- 78. Meal preference cancellation rate
SELECT meal, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY meal;

-- 79. Meal preference ADR
SELECT meal, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY meal;

-- 80. Reserved Room Type Distribution
SELECT reserved_room_type, COUNT(*) AS Total FROM HotelBookings GROUP BY reserved_room_type;

-- 81. Reserved vs Assigned Room Type Mismatches
SELECT COUNT(*) AS UpgradesOrChanges FROM HotelBookings WHERE reserved_room_type != assigned_room_type;

-- 82. Does room change affect cancellation?
SELECT CASE WHEN reserved_room_type != assigned_room_type THEN 'Changed' ELSE 'Same' END AS RoomStatus, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY CASE WHEN reserved_room_type != assigned_room_type THEN 'Changed' ELSE 'Same' END;

-- 83. Room Type Revenue
SELECT reserved_room_type, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled = 0 GROUP BY reserved_room_type ORDER BY Revenue DESC;

-- 84. Average stay by Room Type
SELECT reserved_room_type, AVG(CAST(total_stay AS FLOAT)) AS AvgStay FROM HotelBookings GROUP BY reserved_room_type;

-- 85. ADR by Assigned Room Type
SELECT assigned_room_type, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY assigned_room_type;

-- ================== WEEKEND STAY & BOOKING WINDOW (86-105) ==================
-- 86. Average Weekend Nights vs Week Nights
SELECT AVG(CAST(stays_in_weekend_nights AS FLOAT)) AS AvgWeekend, AVG(CAST(stays_in_week_nights AS FLOAT)) AS AvgWeek FROM HotelBookings;

-- 87. Total Bookings with Zero Weekend Nights
SELECT COUNT(*) AS NoWeekendStay FROM HotelBookings WHERE stays_in_weekend_nights = 0;

-- 88. Bookings with ONLY Weekend Nights
SELECT COUNT(*) AS OnlyWeekendStay FROM HotelBookings WHERE stays_in_weekend_nights > 0 AND stays_in_week_nights = 0;

-- 89. Cancellation Rate by Booking Window
SELECT booking_window, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY booking_window;

-- 90. Revenue by Booking Window
SELECT booking_window, SUM(adr * total_stay) AS Revenue FROM HotelBookings WHERE is_canceled=0 GROUP BY booking_window;

-- 91. ADR by Booking Window
SELECT booking_window, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY booking_window;

-- 92. Family Bookings by Weekend Ratio > 0.5
SELECT COUNT(*) AS WeekendHeavyFamilies FROM HotelBookings WHERE family_booking = 1 AND weekend_ratio > 0.5;

-- 93. Booking Window by Country (Top 5)
SELECT TOP 5 country, booking_window, COUNT(*) AS Total FROM HotelBookings GROUP BY country, booking_window ORDER BY country, Total DESC;

-- 94. ADR by Weekend Ratio buckets
SELECT CASE WHEN weekend_ratio = 0 THEN 'Weekday Only' WHEN weekend_ratio = 1 THEN 'Weekend Only' ELSE 'Mixed' END AS StayType, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY CASE WHEN weekend_ratio = 0 THEN 'Weekday Only' WHEN weekend_ratio = 1 THEN 'Weekend Only' ELSE 'Mixed' END;

-- 95. Lead Time vs Weekend Stay presence
SELECT CASE WHEN stays_in_weekend_nights > 0 THEN 'Has Weekend' ELSE 'No Weekend' END AS WeekendPresence, AVG(lead_time) AS AvgLeadTime FROM HotelBookings GROUP BY CASE WHEN stays_in_weekend_nights > 0 THEN 'Has Weekend' ELSE 'No Weekend' END;

-- 96. Cancellation by Weekend Ratio
SELECT CASE WHEN weekend_ratio = 0 THEN 'Weekday Only' WHEN weekend_ratio = 1 THEN 'Weekend Only' ELSE 'Mixed' END AS StayType, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY CASE WHEN weekend_ratio = 0 THEN 'Weekday Only' WHEN weekend_ratio = 1 THEN 'Weekend Only' ELSE 'Mixed' END;

-- 97. Total Stay distribution
SELECT total_stay, COUNT(*) AS Total FROM HotelBookings GROUP BY total_stay ORDER BY Total DESC;

-- 98. Parking Spaces required vs Cancellations
SELECT required_car_parking_spaces, CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY required_car_parking_spaces;

-- 99. Parking Spaces by Family Bookings
SELECT family_booking, AVG(CAST(required_car_parking_spaces AS FLOAT)) AS AvgParking FROM HotelBookings GROUP BY family_booking;

-- 100. Long Stays (>14 days) Characteristics
SELECT COUNT(*) AS LongStays, AVG(adr) AS LongStayADR, AVG(lead_time) AS LongStayLeadTime FROM HotelBookings WHERE total_stay > 14;

-- 101. Days in waiting list correlation with cancellation
SELECT CASE WHEN days_in_waiting_list > 0 THEN 'Was Waitlisted' ELSE 'No Waitlist' END AS WaitlistStatus, CAST(SUM(is_canceled) AS FLOAT)/COUNT(*) * 100 AS CancelRate FROM HotelBookings GROUP BY CASE WHEN days_in_waiting_list > 0 THEN 'Was Waitlisted' ELSE 'No Waitlist' END;

-- 102. Average ADR for waitlisted bookings
SELECT CASE WHEN days_in_waiting_list > 0 THEN 'Was Waitlisted' ELSE 'No Waitlist' END AS WaitlistStatus, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY CASE WHEN days_in_waiting_list > 0 THEN 'Was Waitlisted' ELSE 'No Waitlist' END;

-- 103. Revenue lost to waitlisted cancellations
SELECT SUM(adr * total_stay) AS LostRevenue FROM HotelBookings WHERE is_canceled = 1 AND days_in_waiting_list > 0;

-- 104. Top 10 longest waitlisted bookings
SELECT TOP 10 * FROM HotelBookings ORDER BY days_in_waiting_list DESC;

-- 105. Summary of Bookings by ADR Category
SELECT adr_category, COUNT(*) AS TotalBookings, AVG(adr) AS AvgADR FROM HotelBookings GROUP BY adr_category;
"""

with open(os.path.join(base_dir, 'Week2', '01_Business_Queries.sql'), 'w') as f:
    f.write(week2_content)

# Week 3
week3_content = """-- ==========================================
-- Week 3: Advanced SQL (Views, Procedures, Functions, Window, CTEs)
-- ==========================================
USE HotelBookingDB;
GO

-- 1. Views
CREATE VIEW vw_RevenueByHotel AS
SELECT hotel, SUM(adr * total_stay) AS TotalRevenue, COUNT(*) AS TotalBookings
FROM HotelBookings WHERE is_canceled = 0 GROUP BY hotel;
GO

-- 2. Stored Procedures
CREATE PROCEDURE sp_GetBookingsByCountry
    @CountryCode VARCHAR(10)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT * FROM HotelBookings WHERE country = @CountryCode;
END;
GO

-- 3. Functions (Scalar)
CREATE FUNCTION fn_CalculateDiscountedADR (@adr FLOAT, @discount FLOAT)
RETURNS FLOAT
AS
BEGIN
    RETURN @adr * (1.0 - @discount);
END;
GO

-- 4. Window Functions
-- Rank Hotels by Revenue per Month using Window Functions
SELECT 
    hotel, arrival_date_month, SUM(adr * total_stay) AS Revenue,
    RANK() OVER (PARTITION BY arrival_date_month ORDER BY SUM(adr * total_stay) DESC) AS RevenueRank
FROM HotelBookings
WHERE is_canceled = 0
GROUP BY hotel, arrival_date_month;
GO

-- 5. CTEs
WITH MonthlyStats AS (
    SELECT arrival_date_month, COUNT(*) AS Bookings, SUM(CAST(is_canceled AS INT)) AS Cancellations
    FROM HotelBookings
    GROUP BY arrival_date_month
)
SELECT arrival_date_month, Bookings, Cancellations, 
       CAST(Cancellations AS FLOAT)/Bookings * 100 AS CancelRate
FROM MonthlyStats;
GO

-- 6. Recursive CTE (Example generating sequence dates)
WITH DateSequence AS (
    SELECT CAST('2015-07-01' AS DATE) AS SeqDate
    UNION ALL
    SELECT DATEADD(day, 1, SeqDate)
    FROM DateSequence
    WHERE SeqDate < '2015-07-31'
)
SELECT * FROM DateSequence;
GO

-- 7. Transactions
BEGIN TRY
    BEGIN TRANSACTION;
    
    -- Example operation
    UPDATE HotelBookings SET adr = 0 WHERE adr < 0;
    
    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    ROLLBACK TRANSACTION;
    PRINT ERROR_MESSAGE();
END CATCH;
GO

-- 8. Triggers
CREATE TRIGGER trg_PreventNegativeADR
ON HotelBookings
AFTER INSERT, UPDATE
AS
BEGIN
    IF EXISTS(SELECT 1 FROM inserted WHERE adr < 0)
    BEGIN
        RAISERROR ('Negative ADR is not allowed.', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO

-- 9. Dynamic SQL
DECLARE @ColName VARCHAR(50) = 'country';
DECLARE @SQL NVARCHAR(MAX);
SET @SQL = 'SELECT ' + @ColName + ', COUNT(*) FROM HotelBookings GROUP BY ' + @ColName;
EXEC sp_executesql @SQL;
GO

-- 10. Performance Optimization
-- Adding covering index for Revenue query
CREATE NONCLUSTERED INDEX IX_HotelBookings_RevenueOpt 
ON HotelBookings (is_canceled) INCLUDE (hotel, adr, total_stay);
GO
"""

with open(os.path.join(base_dir, 'Week3', '01_Advanced_SQL.sql'), 'w') as f:
    f.write(week3_content)

# Week 4
week4_content = """-- ==========================================
-- Week 4: Dashboard Views & Power BI
-- ==========================================
USE HotelBookingDB;
GO

-- 1. Executive KPIs View
CREATE VIEW vw_Executive_KPIs AS
SELECT 
    COUNT(*) AS TotalBookings,
    SUM(CASE WHEN is_canceled = 1 THEN 1 ELSE 0 END) AS TotalCancellations,
    SUM(CASE WHEN is_canceled = 0 THEN adr * total_stay ELSE 0 END) AS TotalRevenue,
    AVG(adr) AS AverageADR,
    AVG(lead_time) AS AverageLeadTime
FROM HotelBookings;
GO

-- 2. Revenue View
CREATE VIEW vw_Revenue_Dashboard AS
SELECT 
    hotel, arrival_date_year, arrival_date_month, arrival_season,
    SUM(adr * total_stay) AS Revenue,
    AVG(adr) AS AvgADR
FROM HotelBookings
WHERE is_canceled = 0
GROUP BY hotel, arrival_date_year, arrival_date_month, arrival_season;
GO

-- 3. Cancellation View
CREATE VIEW vw_Cancellation_Dashboard AS
SELECT 
    hotel, market_segment, customer_type,
    COUNT(*) AS TotalBookings,
    SUM(is_canceled) AS Cancellations,
    CAST(SUM(is_canceled) AS FLOAT) / COUNT(*) * 100 AS CancelRate
FROM HotelBookings
GROUP BY hotel, market_segment, customer_type;
GO

-- 4. Customer View
CREATE VIEW vw_Customer_Dashboard AS
SELECT 
    country, customer_type,
    COUNT(*) AS TotalBookings,
    SUM(total_guests) AS TotalGuests,
    SUM(is_repeated_guest) AS RepeatedGuests,
    SUM(family_booking) AS FamilyBookings
FROM HotelBookings
GROUP BY country, customer_type;
GO

-- 5. Monthly View
CREATE VIEW vw_Monthly_Dashboard AS
SELECT 
    arrival_date_year, arrival_month_number, arrival_date_month,
    COUNT(*) AS TotalBookings,
    SUM(is_canceled) AS Cancellations,
    SUM(CASE WHEN is_canceled = 0 THEN adr * total_stay ELSE 0 END) AS Revenue
FROM HotelBookings
GROUP BY arrival_date_year, arrival_month_number, arrival_date_month;
GO

-- 6. Power BI Detailed Extracts
-- An optimized denormalized view meant specifically for PowerBI imports
CREATE VIEW vw_PowerBI_Master AS
SELECT 
    BookingID, hotel, is_canceled, lead_time,
    arrival_date_year, arrival_date_month, arrival_month_number, arrival_season,
    total_stay, total_guests, family_booking, 
    meal, country, market_segment, distribution_channel,
    is_repeated_guest, deposit_type, customer_type, 
    adr, adr_category, booking_window
FROM HotelBookings;
GO
"""

with open(os.path.join(base_dir, 'Week4', '01_Dashboard_Views.sql'), 'w') as f:
    f.write(week4_content)

print("SQL Analytics Phase completely built!")
