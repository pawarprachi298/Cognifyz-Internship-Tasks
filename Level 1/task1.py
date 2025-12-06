import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Dataset.xlsx")
print("Preview of Data:")
print(df.head())

#top 3 cuisines
top3cuisines = df['Cuisines'].value_counts().head(3)
print("\nTop 3 Cuisines:")
print(top3cuisines)

#percentage
top3cuisines_percentage = (df['Cuisines'].value_counts(normalize=True).head(3) * 100).round(2)
print("\nTop 3 Cuisines with Percentages:")
print(top3cuisines_percentage)

top3cuisines_percentage.plot(kind='bar', color=['skyblue', 'lightgreen', 'salmon'])
plt.title("Top 3 Cuisines")
plt.ylabel("Percentage of Restaurants")
plt.xticks(rotation=0)
for i, value in enumerate(top3cuisines_percentage):
    plt.text(i, value + 0.2, f"{value}%", ha='center', fontsize=10, fontweight='bold')
plt.show()
