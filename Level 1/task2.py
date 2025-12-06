import pandas as pd

df = pd.read_excel("Dataset.xlsx")

print("Preview of Data:")
print(df.head())

#Find top 1 city
topcity = df['City'].value_counts().head(1)
print("\n Highestno_City:")
print(topcity)

#Find avrage
average_ratings = df.groupby('City')['Aggregate rating'].mean().round(2)
print("\nAverage rating in each city:")
print(average_ratings)

#higest rating city
toprating_city=average_ratings.idxmax()
print(f"\nCity with highest average rating: {toprating_city} ({average_ratings.max()})")

