import pandas as pd
import matplotlib.pyplot as pt
df = pd.read_excel("Dataset.xlsx")

#number of restaurants in each price range
price_counts = df['Price range'].value_counts().sort_index()

print("Number of restaurants in each price range:")
print(price_counts)


pt.figure(figsize=(8,5))
bars = pt.bar(price_counts.index.astype(str), price_counts, color=['skyblue', 'lightgreen', 'salmon', 'lightcoral'])

for i, value in enumerate(price_counts):
    pt.text(i, value + 5, str(value), ha='center', fontsize=10, fontweight='bold')

pt.title("Distribution of Price Ranges Among Restaurants")
pt.xlabel("Price Range")
pt.ylabel("Number of Restaurants")
pt.show()

price_percentage = (price_counts / price_counts.sum()) * 100
print("\nPercentage of restaurants in each price range:")
print(price_percentage.round(2))
