-- ==========================================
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
