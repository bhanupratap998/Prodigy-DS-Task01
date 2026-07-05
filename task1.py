import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Create Histogram
plt.figure(figsize=(10,6))
plt.hist(df["2024"].dropna(), bins=20)

plt.title("Distribution of Population in 2024")
plt.xlabel("Population")
plt.ylabel("Number of Countries")

plt.savefig("histogram.png")
plt.close()

# Top 10 countries by population in 2024

# Keep only real countries (3-letter country code)
top10 = df[df["Country Code"].str.len() == 3]

# Select required columns
top10 = top10[["Country Name", "2024"]].dropna()

# Sort by population
top10 = top10.sort_values(by="2024", ascending=False)

# Top 10 countries
top10 = top10.head(10)

top10 = top10.sort_values(by="2024", ascending=False)

top10 = top10.head(10)

plt.figure(figsize=(12,6))

plt.bar(top10["Country Name"], top10["2024"], color="green")
for i, value in enumerate(top10["2024"]):
    plt.text(i, value, f'{value/1e9:.2f}B', ha='center', va='bottom', fontsize=9)

plt.title("Top 10 Most Populated Countries (2024)")
plt.xlabel("Country")
plt.ylabel("Population")

plt.xticks(rotation=45)

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()