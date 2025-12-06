import pandas as pd
import matplotlib.pyplot as pt
df = pd.read_excel("Dataset.xlsx")

#percentage of restaurants offering online delivery
delivery_counts = df['Has Online delivery'].value_counts()
delivery_percentage = (delivery_counts / delivery_counts.sum()) * 100

print("Percentage of restaurants offering online delivery:")
print(delivery_percentage.round(2))

#average ratings
avg_rating_delivery = df.groupby('Has Online delivery')['Aggregate rating'].mean().round(2)

print("\nAverage Rating (Online Delivery vs No Online Delivery):")
print(avg_rating_delivery)
pt.figure(figsize=(6,4))
bars = pt.bar(avg_rating_delivery.index.astype(str), avg_rating_delivery, color=['skyblue','salmon'])

for i, value in enumerate(avg_rating_delivery):
    pt.text(i, value + 0.05, str(value), ha='center', fontsize=10, fontweight='bold')

pt.title("Average Ratings: Online Delivery vs No Online Delivery")
pt.xlabel("Online Delivery Available?")
pt.ylabel("Average Rating")
pt.show()
