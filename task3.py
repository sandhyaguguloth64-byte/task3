import pandas as pd

# Load data
df = pd.read_csv("traffic.csv")

# Total Page Views
total_page_views = df["page_views"].sum()

# Average Session Duration
avg_session_duration = df["session_duration"].mean()

# Drop-off Analysis
drop_off_count = (df["drop_off"] == "Yes").sum()
drop_off_rate = (drop_off_count / len(df)) * 100

# Most Visited Page
most_visited = df.groupby("page")["page_views"].sum().idxmax()

print("Web Traffic Analytics")
print("-" * 30)
print("Total Visitors:", len(df))
print("Total Page Views:", total_page_views)
print("Average Session Duration:", round(avg_session_duration, 2), "seconds")
print("Drop-off Rate:", round(drop_off_rate, 2), "%")
print("Most Visited Page:", most_visited)

print("\nUser Journey:")
for _, row in df.iterrows():
    print(f"User {row['user_id']} -> {row['page']} -> Drop Off: {row['drop_off']}")