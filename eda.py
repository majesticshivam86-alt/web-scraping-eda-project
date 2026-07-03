import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_csv("books.csv")

# -------------------------------
# Display Dataset
# -------------------------------
print("========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== DATASET INFO ==========")
df.info()

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# -------------------------------
# Clean Price Column
# -------------------------------
df["Price"] = df["Price"].str.replace(r"[^0-9.]", "", regex=True)
df["Price"] = df["Price"].astype(float)

# -------------------------------
# Statistics
# -------------------------------
print("\n========== STATISTICS ==========")
print(df.describe())

print("\nAverage Price:", round(df["Price"].mean(), 2))
print("Highest Price:", df["Price"].max())
print("Lowest Price:", df["Price"].min())

# Most expensive book
expensive = df.loc[df["Price"].idxmax()]

print("\n========== MOST EXPENSIVE BOOK ==========")
print(expensive)

# -------------------------------
# Histogram
# -------------------------------
plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=10)

plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.savefig("screenshots/histogram.png")

plt.show()

# -------------------------------
# Bar Chart
# -------------------------------
top10 = df.sort_values("Price", ascending=False).head(10)

plt.figure(figsize=(12,6))

plt.bar(top10["Book"], top10["Price"])

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Book")
plt.ylabel("Price (£)")
plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("screenshots/bar_chart.png")

plt.show()

# -------------------------------
# Line Chart
# -------------------------------
plt.figure(figsize=(10,5))

plt.plot(df["Price"], marker="o")

plt.title("Book Prices")
plt.xlabel("Book Number")
plt.ylabel("Price (£)")

plt.savefig("screenshots/line_chart.png")

plt.show()

# -------------------------------
# Box Plot
# -------------------------------
plt.figure(figsize=(6,5))

plt.boxplot(df["Price"])

plt.title("Book Price Distribution")

plt.savefig("screenshots/box_plot.png")

plt.show()

# -------------------------------
# Pie Chart
# -------------------------------
availability = df["Availability"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    availability,
    labels=availability.index,
    autopct="%1.1f%%"
)

plt.title("Availability of Books")

plt.savefig("screenshots/pie_chart.png")

plt.show()

print("\n========================================")
print("EDA Completed Successfully!")
print("All charts are saved inside the screenshots folder.")
print("========================================")