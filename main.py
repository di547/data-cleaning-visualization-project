import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data.csv")

print("Original Data:")
print(df)

# -----------------------------
# 🔹 Data Cleaning
# -----------------------------

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values (numeric columns)
df.fillna(df.mean(numeric_only=True), inplace=True)

# -----------------------------
# 🔹 Save Cleaned Data FIRST
# -----------------------------
df.to_csv("cleaned_data.csv", index=False)
print("✅ Cleaned data saved as cleaned_data.csv")

# -----------------------------
# 🔹 Visualization
# -----------------------------

# 1. Bar Chart
plt.figure()
df['Sales'].plot(kind='bar')
plt.title("Sales Data")
plt.xlabel("Index")
plt.ylabel("Sales")
plt.savefig("sales_chart.png")  # Save image
plt.show()

# 2. Heatmap
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")  # Save image
plt.show()

# -----------------------------
print("🎉 Project Completed Successfully!")
