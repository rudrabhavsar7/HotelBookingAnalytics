-- ==========================================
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
FROM 'D:\Infotact\project2\Hotel-Booking-SQL\HotelBookingAnalytics\Dataset\clean_hotel_bookings.csv'
WITH (
    FORMAT='CSV',
    FIRSTROW=2,
    FIELDTERMINATOR=',',
    ROWTERMINATOR='\n'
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
