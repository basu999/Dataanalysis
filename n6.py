"""import pandas as pd
import numpy as np

df=pd.read_csv("ecm.csv")
print(df.head)
print(df.tail)

total_revenue = df['Sales'].sum()
print("Total Revenue:", total_revenue)

category_sales = df.groupby('Category')['Sales'].sum()

highest_category = category_sales.idxmax()
highest_sales = category_sales.max()

print("Category with Highest Sales:", highest_category)
print("Total Sales:", highest_sales)

region_sales = df.groupby('Region')['Sales'].sum()

best_region = region_sales.idxmax()
highest_sales = region_sales.max()

print("Best Performing Region:", best_region)
print("Total Sales:", highest_sales)

customer_sales = df.groupby('Customer')['Sales'].sum()

top_5_customers = customer_sales.sort_values(ascending=False).head(5)

print("Top 5 Customers by Purchase Value:")
print(top_5_customers)

df['OrderDate'] = pd.to_datetime(df['OrderDate'])

df['Month'] = df['OrderDate'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

print(monthly_sales)

loss_orders = df[df['Profit'] < 0]

print("Loss Making Orders:")
print(loss_orders)

df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['ShipDate'] = pd.to_datetime(df['ShipDate'])

df['DeliveryTime'] = (df['ShipDate'] - df['OrderDate']).dt.days

average_delivery_time = df['DeliveryTime'].mean()

print("Average Delivery Time (in days):", average_delivery_time)

customer_orders = df.groupby('CustomerID')['OrderID'].nunique()"""


#p2
"""import pandas as pd
import numpy as np

df = pd.read_csv("sales.csv")
print(df.info())
print(df.shape)
print(df.describe)
print(df.isnull().sum())
print(df.columns.tolist)

df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

df['product_category'] = df['product_category'].fillna('Unknown')

df = df[df['price'] > 0]

df['revenue'] = df['price'] * df['quantity']

print("Cleaned Data Shape:", df.shape)

top_products = (
    df.groupby('product_category')['revenue']
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

print("\nTop Selling Categories by Revenue:")
print(top_products.head())

df['year_month'] = df['order_date'].dt.to_period('M')

monthly_sales = (
    df.groupby('year_month')['revenue']
    .sum()
    .reset_index()
)

monthly_sales['monthly_growth_%'] = (
    monthly_sales['revenue']
    .pct_change() * 100
)

print("\nMonthly Sales Growth:")
print(monthly_sales.head())

return_rate = (
    df.groupby('product_category')['returned']
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)

return_rate.rename(columns={'returned': 'return_rate'}, inplace=True)

print("\nHigh Return Rate Categories:")
print(return_rate.head())

purchase_freq = (
    df.groupby('customer_id')['order_id']
    .count()
    .reset_index(name='purchase_count')
)

def segment(x):
    if x == 1:
        return "One-time"
    elif x <= 5:
        return "Occasional"
    else:
        return "Frequent"

purchase_freq['customer_segment'] = purchase_freq['purchase_count'].apply(segment)

customer_segments_summary = (
    purchase_freq['customer_segment']
    .value_counts()
    .reset_index()
)

customer_segments_summary.columns = ['segment', 'customer_count']

print("\nCustomer Segmentation Summary:")
print(customer_segments_summary)

df['day_of_week'] = df['order_date'].dt.day_name()
df['hour'] = df['order_date'].dt.hour

peak_days = (
    df.groupby('day_of_week')['revenue']
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

peak_hours = (
    df.groupby('hour')['revenue']
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

print("\nPeak Shopping Days:")
print(peak_days.head())

print("\nPeak Shopping Hours:")
print(peak_hours.head())

df.to_csv("sales_dashboard_dataset.csv", index=False)

print("\nDashboard dataset saved successfully!")"""

#p3
"""import pandas as pd
import numpy as np
df = pd.read_csv("content.csv")

print("Original Shape:", df.shape)
print(df.head())

if 'watch_date' in df.columns:
    df['watch_date'] = pd.to_datetime(df['watch_date'], errors='coerce')

df = df.dropna(subset=['user_id', 'content_id'])

df['genre'] = df['genre'].fillna("Unknown")
df['region'] = df['region'].fillna("Unknown")

df = df[df['watch_time_minutes'] > 0]

print("Cleaned Shape:", df.shape)

genre_region = (
    df.groupby(['region', 'genre'])['watch_time_minutes']
    .sum()
    .reset_index()
    .sort_values(['region', 'watch_time_minutes'], ascending=[True, False])
)

print("\nMost Watched Genres by Region:")
print(genre_region.head(10))

if 'episode_id' in df.columns:
    binge_data = (
        df.groupby(['user_id', df['watch_date'].dt.date])
        .size()
        .reset_index(name='episodes_watched')
    )

    binge_users = binge_data[binge_data['episodes_watched'] >= 3]

    print("\nNumber of Binge Sessions:", binge_users.shape[0])

avg_watch_user = (
    df.groupby('user_id')['watch_time_minutes']
    .mean()
    .reset_index(name='avg_watch_time_minutes')
)

print("\nAverage Watch Time per User:")
print(avg_watch_user.head())

if 'completed' in df.columns:
    dropoff = (
        df.groupby('content_id')
        .agg(
            total_views=('user_id', 'count'),
            completions=('completed', 'sum')
        )
        .reset_index()
    )

    dropoff['dropoff_rate'] = (
        (dropoff['total_views'] - dropoff['completions']) 
        / dropoff['total_views']
    )

    dropoff = dropoff.sort_values('dropoff_rate', ascending=False)

    print("\nHighest Drop-off Content:")
    print(dropoff.head())

if 'completed' in df.columns:
    investment_analysis = (
        df.groupby('genre')
        .agg(
            total_watch_time=('watch_time_minutes', 'sum'),
            avg_completion=('completed', 'mean')
        )
        .reset_index()
        .sort_values(['total_watch_time', 'avg_completion'], ascending=False)
    )
else:
    investment_analysis = (
        df.groupby('genre')
        .agg(
            total_watch_time=('watch_time_minutes', 'sum')
        )
        .reset_index()
        .sort_values('total_watch_time', ascending=False)
    )

print("\nTop 10 Genres to Invest In:")
print(investment_analysis.head(10))

df.to_csv("netflix_viewer_behavior_dashboard.csv", index=False)

print("\nViewer behavior dataset saved successfully!")
"""

#p4
import pandas as pd
import numpy as np

df = pd.read_csv("ride.csv")
print(df.info())
print(df.shape)
print(df.describe)
print(df.isnull().sum())
print(df.columns.tolist)

