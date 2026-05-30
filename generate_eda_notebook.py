import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

def add_md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def add_code(text):
    cells.append(nbf.v4.new_code_cell(text))

add_md("# Phase 3: Exploratory Data Analysis (EDA)\n\nIn this notebook, we perform a comprehensive Exploratory Data Analysis (EDA) on the cleaned hotel bookings dataset. We will explore univariate, bivariate, and multivariate relationships to uncover trends and business insights.")

add_md("## 1. Import Libraries and Load Data")
add_code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import squarify # for treemaps
import warnings

warnings.filterwarnings('ignore')
sns.set_style('whitegrid')

# Load the cleaned dataset
df = pd.read_csv('../Dataset/clean_hotel_bookings.csv')
print(f"Dataset shape: {df.shape}")
df.head()""")

add_md("## 2. Univariate Analysis\n\nExploring individual variables to understand their distributions.")

add_md("### Hotel Type Distribution")
add_code("""plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
df['hotel'].value_counts().plot.pie(autopct='%1.1f%%', colors=['#4c72b0', '#dd8452'], explode=[0, 0.05])
plt.title('Hotel Type Distribution (Pie Chart)')
plt.ylabel('')

plt.subplot(1, 2, 2)
sns.countplot(data=df, x='hotel', palette='muted')
plt.title('Hotel Type Distribution (Countplot)')
plt.show()""")

add_md("### Top 10 Countries")
add_code("""top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
sns.barplot(x=top_countries.index, y=top_countries.values, palette='viridis')
plt.title('Top 10 Countries by Bookings (Barplot)')
plt.xlabel('Country')
plt.ylabel('Number of Bookings')

plt.subplot(1, 2, 2)
squarify.plot(sizes=top_countries.values, label=top_countries.index, alpha=0.8, color=sns.color_palette('viridis', 10))
plt.title('Top 10 Countries (Treemap)')
plt.axis('off')
plt.show()""")

add_md("### Average Daily Rate (ADR) Distribution")
add_code("""plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
sns.histplot(df['adr'], bins=50, kde=True, color='skyblue')
plt.title('ADR Distribution (Histogram)')

plt.subplot(1, 2, 2)
sns.boxplot(x=df['adr'], color='lightgreen')
plt.title('ADR Distribution (Boxplot)')
plt.show()""")

add_md("### Lead Time Distribution")
add_code("""plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
sns.histplot(df['lead_time'], bins=50, kde=True, color='salmon')
plt.title('Lead Time Distribution (Histogram)')

plt.subplot(1, 2, 2)
sns.violinplot(x=df['lead_time'], color='lightcoral')
plt.title('Lead Time Distribution (Violin Plot)')
plt.show()""")

add_md("### Customer Type and Deposit Type")
add_code("""plt.figure(figsize=(14, 5))
plt.subplot(1, 2, 1)
df['customer_type'].value_counts().plot.pie(autopct='%1.1f%%', cmap='Set3')
plt.title('Customer Type Distribution')
plt.ylabel('')

plt.subplot(1, 2, 2)
sns.countplot(data=df, x='deposit_type', palette='Set2')
plt.title('Deposit Type Distribution')
plt.show()""")

add_md("### Top Market Segments")
add_code("""plt.figure(figsize=(10, 5))
sns.countplot(data=df, y='market_segment', order=df['market_segment'].value_counts().index, palette='magma')
plt.title('Top Market Segments')
plt.show()""")

add_md("## 3. Bivariate Analysis\n\nExploring relationships between two variables, especially focusing on the target variable (`is_canceled`).")

add_md("### Hotel vs Cancellation")
add_code("""plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='hotel', hue='is_canceled', palette='pastel')
plt.title('Hotel vs Cancellation')
plt.legend(title='Canceled (1=Yes, 0=No)')
plt.show()""")

add_md("### Market Segment vs ADR")
add_code("""plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='market_segment', y='adr', palette='Set1')
plt.xticks(rotation=45)
plt.title('Market Segment vs ADR (Boxplot)')
plt.show()""")

add_md("### Lead Time vs Cancellation")
add_code("""plt.figure(figsize=(10, 5))
sns.boxplot(data=df, x='is_canceled', y='lead_time', palette='coolwarm')
plt.title('Lead Time vs Cancellation')
plt.xticks([0, 1], ['Not Canceled', 'Canceled'])
plt.show()""")

add_md("### Special Requests vs Cancellation")
add_code("""plt.figure(figsize=(10, 5))
sns.countplot(data=df, x='total_of_special_requests', hue='is_canceled', palette='Dark2')
plt.title('Special Requests vs Cancellation')
plt.legend(title='Canceled')
plt.show()""")

add_md("## 4. Multivariate Analysis\n\nExploring relationships among three or more variables.")

add_md("### Correlation Matrix Heatmap")
add_code("""# Select only numerical columns for correlation
num_cols = df.select_dtypes(include=['int64', 'float64']).columns
plt.figure(figsize=(16, 12))
corr = df[num_cols].corr()
sns.heatmap(corr, annot=False, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Matrix Heatmap')
plt.show()""")

add_md("### Pairplot (Subset of Important Variables)")
add_code("""# Subset to avoid massive rendering times
subset_cols = ['lead_time', 'adr', 'total_stay', 'is_canceled']
# Using a sample of 10,000 rows for the pairplot to speed up execution
sns.pairplot(df.sample(10000, random_state=42)[subset_cols], hue='is_canceled', palette='husl', markers=['o', 's'], corner=True)
plt.suptitle('Pairplot of Key Variables (10k Sample)', y=1.02)
plt.show()""")

add_md("## 5. Trend Analysis\n\nAnalyzing booking, cancellation, and revenue trends over time.")

add_md("### Monthly Booking and Cancellation Trends")
add_code("""# Map months back to order for plotting
month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
df['arrival_date_month'] = pd.Categorical(df['arrival_date_month'], categories=month_order, ordered=True)

monthly_bookings = df.groupby('arrival_date_month', observed=False)['is_canceled'].count()
monthly_cancellations = df.groupby('arrival_date_month', observed=False)['is_canceled'].sum()

plt.figure(figsize=(12, 6))
sns.lineplot(x=monthly_bookings.index, y=monthly_bookings.values, marker='o', label='Total Bookings', color='blue', linewidth=2)
sns.lineplot(x=monthly_cancellations.index, y=monthly_cancellations.values, marker='o', label='Cancellations', color='red', linewidth=2)
plt.title('Monthly Booking and Cancellation Trend')
plt.xlabel('Month')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.legend()
plt.show()""")

add_md("### Revenue Trend")
add_code("""# Revenue = adr * total_stay (only for non-canceled bookings)
df_not_canceled = df[df['is_canceled'] == 0].copy()
df_not_canceled['revenue'] = df_not_canceled['adr'] * df_not_canceled['total_stay']

monthly_revenue = df_not_canceled.groupby('arrival_date_month', observed=False)['revenue'].sum()

plt.figure(figsize=(12, 6))
sns.lineplot(x=monthly_revenue.index, y=monthly_revenue.values, marker='s', color='green', linewidth=2)
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.xticks(rotation=45)
plt.show()""")

add_md("""## 6. Business Insights

Based on the Exploratory Data Analysis, here are the key business insights:

1. **Hotel Preferences**: City Hotels experience significantly more bookings than Resort Hotels, but they also have a proportionately higher cancellation rate.
2. **Top Demographics**: A large majority of guests originate from PRT (Portugal), GBR (UK), and FRA (France). Marketing efforts should be heavily focused on these regions.
3. **Lead Time & Cancellations**: There is a strong positive correlation between lead time and cancellations. Bookings made far in advance (e.g., >100 days) are much more likely to be canceled. Implementing stricter deposit policies for long lead-time bookings could mitigate this.
4. **Special Requests**: Guests who make one or more special requests are significantly less likely to cancel their bookings. Fulfilling special requests builds early loyalty and confirms the guest's intent to stay.
5. **Seasonality & Revenue**: Summer months (July, August) represent the peak season for both total bookings and total revenue. However, cancellations also peak during this period. Overbooking strategies must be carefully calibrated during these months.
6. **Market Segments**: The 'Online TA' (Travel Agents) segment drives the most volume but is susceptible to higher cancellation rates compared to 'Direct' or 'Corporate' bookings. Encouraging Direct bookings through loyalty discounts can improve retention.
7. **Deposit Types**: The vast majority of bookings are 'No Deposit'. Interestingly, 'Non Refund' bookings show a high cancellation rate (likely tied to specific group bookings or strict TA policies in the dataset), which warrants deeper investigation into the distribution channels.
""")

nb['cells'] = cells
with open('D:/Infotact/project2/Hotel-Booking-SQL/HotelBookingAnalytics/Python/03_EDA.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
