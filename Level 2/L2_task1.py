import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_excel("Dataset.xlsx")

#rating ranges
bins = [0, 2, 3, 4, 4.5, 5]
labels = ["0.0 - 1.9", "2.0 - 2.9", "3.0 - 3.9", "4.0 - 4.4", "4.5 - 5.0"]
df["Rating Range"] = pd.cut(df["Aggregate rating"], bins=bins, labels=labels, include_lowest=True)

#how many restaurants fall into each range
rating_dist = df["Rating Range"].value_counts().sort_index()

print("Distribution of Rating Ranges:")
print(rating_dist)

most_common_range = rating_dist.idxmax()
print(f"\nMost common rating range: {most_common_range}")

#bar chart
plt.figure(figsize=(8,5))
plt.bar(rating_dist.index, rating_dist.values, color='lightblue')

for i, v in enumerate(rating_dist.values):
    plt.text(i, v + 20, str(v), ha='center', fontweight='bold')

plt.title("Distribution of Aggregate Rating Ranges")
plt.xlabel("Rating Range")
plt.ylabel("Number of Restaurants")
plt.show()

#average number of votes
avg_votes = df["Votes"].mean().round(2)
print(f"\nAverage number of votes per restaurant: {avg_votes}")
