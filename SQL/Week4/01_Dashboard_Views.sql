-- ==========================================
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
