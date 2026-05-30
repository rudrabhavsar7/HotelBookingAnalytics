# Hotel Booking Analytics

## Project Overview
This project involves analyzing the Kaggle Hotel Booking Demand dataset to uncover patterns in hotel bookings, cancellations, and customer behavior. The analysis is performed using Python for initial exploration, SQL for data querying, and Power BI for interactive dashboarding.

## Business Problem
Hotels face significant revenue loss due to booking cancellations and sub-optimal pricing strategies. Understanding the factors that influence cancellations, the best time to book, and the characteristics of different customer segments is crucial for maximizing occupancy rates and revenue.

## Objectives
- Analyze booking trends and cancellation patterns.
- Identify the most profitable customer segments.
- Provide actionable recommendations to reduce cancellations and optimize pricing.
- Build interactive dashboards for stakeholders to monitor key performance indicators (KPIs).

## Dataset Description
The dataset contains booking information for a city hotel and a resort hotel, including details such as when the booking was made, length of stay, the number of adults/children, and available parking spaces. 
Source: [Kaggle Hotel Booking Demand Dataset](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)

## Tech Stack
- **Python**: Data Loading, Cleaning, and Initial EDA (Pandas, NumPy, Matplotlib, Seaborn)
- **SQL Server (SSMS)**: Advanced Data Querying and Manipulation
- **Power BI**: Data Visualization and Interactive Dashboards

## Folder Structure
```
HotelBookingAnalytics/
├── Dataset/         # Raw and processed datasets
├── Python/          # Jupyter notebooks for data analysis
├── SQL/             # SQL scripts for data exploration and analysis
├── PowerBI/         # Power BI dashboard files (.pbix)
├── Reports/         # Exported reports (PDFs, PPTs)
├── README.md        # Project documentation
└── requirements.txt # Python dependencies
```

## How to Run
1. Clone this repository.
2. Download the dataset from Kaggle and place it in the `Dataset/` folder.
3. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Jupyter notebooks in the `Python/` folder to reproduce the analysis.
