import pandas as pd
df = pd.read_excel("Dataset.xlsx")

#count most common cuisine combinations
combo_counts = df['Cuisines'].value_counts().head(10)
print("Top 10 Most Common Cuisine Combinations:")
print(combo_counts)
combo_rating = df.groupby('Cuisines')['Aggregate rating'].mean().round(2)

print("\nAverage Rating per Cuisine Combination:")
print(combo_rating.head(12))

#merge counts and avg ratings
combo_summary = pd.DataFrame({
    'Count': combo_counts,
    'Average Rating': combo_rating
}).dropna().sort_values("Count", ascending=False)

print("\nCuisine Combinations with Frequency and Ratings:")
print(combo_summary)
