let
    // 1. Connect to the cleaned CSV file
    Source = Csv.Document(File.Contents("D:\Infotact\project2\Hotel-Booking-SQL\HotelBookingAnalytics\Dataset\clean_hotel_bookings.csv"),[Delimiter=",", Columns=40, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    // 2. Change Data Types mapping to precise Power BI types
    ChangeTypes = Table.TransformColumnTypes(PromoteHeaders,{
        {"is_canceled", Int64.Type},
        {"lead_time", Int64.Type},
        {"arrival_date_year", Int64.Type},
        {"arrival_date_week_number", Int64.Type},
        {"arrival_date_day_of_month", Int64.Type},
        {"stays_in_weekend_nights", Int64.Type},
        {"stays_in_week_nights", Int64.Type},
        {"adults", Int64.Type},
        {"children", Int64.Type},
        {"babies", Int64.Type},
        {"is_repeated_guest", Int64.Type},
        {"previous_cancellations", Int64.Type},
        {"previous_bookings_not_canceled", Int64.Type},
        {"booking_changes", Int64.Type},
        {"agent", Int64.Type},
        {"company", Int64.Type},
        {"days_in_waiting_list", Int64.Type},
        {"adr", type number},
        {"required_car_parking_spaces", Int64.Type},
        {"total_of_special_requests", Int64.Type},
        {"total_stay", Int64.Type},
        {"total_guests", Int64.Type},
        {"family_booking", Int64.Type},
        {"arrival_month_number", Int64.Type},
        {"weekend_ratio", type number},
        {"reservation_status_date", type date}
    }),

    // 3. Construct a real Date Column from Year, Month Name, and Day for Time Intelligence
    AddFullArrivalDate = Table.AddColumn(ChangeTypes, "ArrivalDate", each Date.FromText(Text.From([arrival_date_year]) & "-" & [arrival_date_month] & "-" & Text.From([arrival_date_day_of_month]))),
    ChangeArrivalDateType = Table.TransformColumnTypes(AddFullArrivalDate,{{"ArrivalDate", type date}}),
    
    // 4. Add Conditional Columns for better Labeling in visual tooltips
    AddCanceledLabel = Table.AddColumn(ChangeArrivalDateType, "Cancellation Status", each if [is_canceled] = 1 then "Canceled" else "Completed"),
    AddRepeatedLabel = Table.AddColumn(AddCanceledLabel, "Guest Type", each if [is_repeated_guest] = 1 then "Repeated" else "New")
in
    AddRepeatedLabel
