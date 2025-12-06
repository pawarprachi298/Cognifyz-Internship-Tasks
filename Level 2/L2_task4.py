import pandas as pd
df = pd.read_excel("Dataset.xlsx")

#restaurant chains 
chain_counts = df['Restaurant Name'].value_counts()
chains = chain_counts[chain_counts > 1]
print("Restaurant Chains Found:")
print(chains)

#average rating and popularity for each chain
chain_analysis = df.groupby('Restaurant Name').agg(
    Branch_Count=('Restaurant Name', 'count'),
    Average_Rating=('Aggregate rating', 'mean'),
    Average_Votes=('Votes', 'mean')
).round(2)

chain_analysis = chain_analysis[chain_analysis['Branch_Count'] > 1]

print("\nRatings & Popularity of Chains:")
print(chain_analysis.sort_values("Branch_Count", ascending=False))
