# Data Cleaning Report

## Overview
This document summarizes the data cleaning and transformation steps applied to the Kaggle Hotel Booking Demand dataset during Phase 2. The process ensures data quality, consistency, and creates new analytical features for advanced exploration.

## 1. Handling Missing Values
Several columns contained missing data which were treated as follows:
- **`agent`**: Replaced null values with `0`, representing bookings made without an agent.
- **`company`**: Replaced null values with `0`, representing bookings made without a company.
- **`children`**: Replaced null values with `0`, as these usually imply no children on the booking.
- **`country`**: Replaced null values with `'Unknown'`, preserving the record while indicating missing geolocation data.

## 2. Removing Duplicate Records
The dataset contained numerous exact duplicate rows. These duplicates were safely removed to prevent bias and overcounting during analysis.

## 3. Handling Impossible Values
Bookings that listed `0` adults, `0` children, and `0` babies simultaneously were dropped because a booking with zero total guests is invalid and impossible.

## 4. Handling ADR Outliers (IQR Method)
The Average Daily Rate (`adr`) exhibited extreme values. We used the **Interquartile Range (IQR)** method to filter out anomalies:
- Calculated Q1 (25th percentile) and Q3 (75th percentile).
- Computed `IQR = Q3 - Q1`.
- Established boundaries: `Lower Bound = Q1 - 1.5 * IQR`, `Upper Bound = Q3 + 1.5 * IQR`.
- Dropped all rows with `adr` outside these boundaries to ensure robust financial metrics.
- Generated Before/After comparison boxplots to visualize the distribution correction.

## 5. Feature Engineering
We engineered new columns to facilitate deeper insights:
- **`total_stay`**: Sum of weekend and week nights.
- **`total_guests`**: Sum of adults, children, and babies.
- **`family_booking`**: Binary feature (1 if children/babies are present, else 0).
- **`arrival_month_number`**: Numerical representation of the arrival month (1-12).
- **`arrival_season`**: Categorization into Winter, Spring, Summer, and Fall based on the month.
- **`weekend_ratio`**: Ratio of weekend nights to the total stay duration.
- **`booking_window`**: Categorized `lead_time` into distinct windows (Last Minute, Short, Medium, Long, Very Long).
- **`adr_category`**: Categorized `adr` into Low, Medium, and High based on statistical quantiles.

## Output
The final cleaned dataset was exported as `clean_hotel_bookings.csv` in the `Dataset/` folder, ready for Phase 3 (Data Analysis and SQL imports).
