# Power BI Dashboard Documentation & Specifications

## Overview
This document serves as the architectural blueprint for building the Hotel Booking Analytics Power BI Dashboard. It outlines design specifications, theme elements, and page-by-page layout guidelines.

---

## 🎨 Theme & Design Specifications

### Color Palette
- **Primary Blue (Accent/Revenue):** `#2563EB`
- **Secondary Orange (Warnings/Cancellations):** `#F59E0B`
- **Success Green (Completed/Favorable):** `#10B981`
- **Danger Red (High Cancellations):** `#EF4444`
- **Background (Canvas):** `#F8FAFC` (Light Slate)
- **Card Background:** `#FFFFFF` (White)
- **Text Primary (Titles):** `#0F172A`
- **Text Secondary (Labels):** `#64748B`

### Typography (Fonts)
- **Primary Font:** `Inter` (or `Segoe UI` if Inter is unavailable)
- **Dashboard Title:** 24pt, Bold, Primary Text Color
- **Card KPI Values:** 28pt, Semi-Bold, Accent Color
- **Chart Titles:** 14pt, Semi-Bold, Primary Text Color
- **Axis Labels:** 10pt, Regular, Secondary Text Color

### Icons (Suggested FontAwesome or SVG equivalents)
- **Total Bookings:** Calendar Check 📅
- **Cancellation Rate:** Times Circle ❌
- **Average ADR:** Dollar Sign 💲
- **Average Stay:** Bed 🛏️
- **Revenue:** Chart Line 📈

---

## 📐 Layout Specifications (Global)
- **Canvas Size:** 16:9 (1280 x 720 px)
- **Sidebar Menu:** Left-aligned, 80px width, containing navigation icons linking to all 5 pages.
- **Header:** Top bar, 60px height. Contains Dashboard Title, Date Slicer (Arrival Date), and Hotel Filter (City vs Resort).
- **Cards (KPIs):** Arranged horizontally beneath the header.
- **Visual Borders:** Rounded corners (8px radius), subtle drop shadow (10% opacity, Y=4, Blur=8).

---

## 📄 Page Guidelines

### Page 1: Executive Dashboard (Overview)
**Goal:** High-level summary of business performance.
- **Top Row (Cards):** Total Bookings, Cancellation Rate, Average ADR, Average Stay, Revenue.
- **Middle Left (Line Chart):** Monthly Booking Trend (X = Month, Y = Total Bookings).
- **Middle Right (Line/Area Chart):** ADR Trend over Time (X = Month, Y = Avg ADR).
- **Bottom Left (Donut Chart):** Hotel Comparison (Bookings by City vs Resort).
- **Bottom Center (Gauge/KPI Chart):** Cancellation Rate vs Target (e.g., Target < 30%).
- **Bottom Right (Map):** Country Map displaying Bookings by Geography.

### Page 2: Customer Analytics
**Goal:** Deep dive into demographics and customer types.
- **Top Row (Cards):** Total Guests, Family Bookings, Repeated Guests.
- **Left Column (Bar Chart):** Bookings by Customer Type (Transient, Contract, etc.).
- **Center (Treemap):** Top 10 Countries by Total Guests.
- **Right Column (Donut Chart):** Guest Type (New vs Repeated).
- **Bottom Row (Matrix Table):** Country, Average Stay, Total Revenue, Special Requests.

### Page 3: Revenue Analytics
**Goal:** Financial performance breakdown.
- **Top Row (Cards):** Total Revenue, Avg Revenue Per Guest, Revenue YTD.
- **Top Visual (Waterfall Chart):** Revenue by Market Segment.
- **Bottom Left (Bar Chart):** Revenue by Room Type (Reserved vs Assigned).
- **Bottom Right (Scatter Plot):** ADR vs Lead Time (Bubble size = Total Stay).

### Page 4: Booking Trends
**Goal:** Insights into how and when people book.
- **Top Row (Cards):** Avg Lead Time, Weekend Stay Bookings.
- **Left Column (Column Chart):** Bookings by Booking Window (Last minute, Medium, Long).
- **Right Column (Ribbon Chart):** Market Segment Distribution over Months.
- **Bottom Row (Line Chart):** Advance Booking Window correlation to Average Stay.

### Page 5: Cancellation Analysis
**Goal:** Identifying factors contributing to cancellations.
- **Top Row (Cards):** Total Cancellations, Lost Revenue.
- **Left Column (Funnel Chart):** Cancellations by Deposit Type (No Deposit, Non Refund, Refundable).
- **Center (Clustered Bar Chart):** Lead Time Bins vs Cancellation Rate.
- **Right Column (Donut Chart):** Cancellations by Market Segment.
- **Bottom Row (Decomposition Tree):** Analyze 'Cancellation Rate' by Hotel -> Customer Type -> Deposit Type -> Room Type.

---
**Setup Instructions:**
1. Open Power BI Desktop.
2. Go to `View > Themes > Browse for themes` and import `PowerBI_Theme.json`.
3. Open `Get Data > Blank Query`, click `Advanced Editor`, and paste the code from `PowerQuery_Transformations.m`.
4. Click `Close & Apply`.
5. Create a new Measure table and copy-paste the formulas from `DAX_Measures.txt`.
6. Follow the Page Layout Guidelines above to drag-and-drop your visuals.
