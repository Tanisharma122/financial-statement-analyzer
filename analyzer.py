import pandas as pd

print("Financial Statement Analyzer Started")

# Step 1: Ask user for file name
file_name = input("Enter Excel file name (with .xlsx extension): ")

# Step 2: Ask for sheet name
sheet_name = input("Enter the sheet name: ")

print("Loading your Excel file...")

# Step 3: Load the Excel file
try:
    df = pd.read_excel(file_name, sheet_name=sheet_name)
    print("File loaded successfully!")
except Exception as e:
    print("Error loading file:", e)
    exit()

# Step 4: Show first 5 rows of data
print("\nHere is your data:")
print(df.head())

# Step 5: Calculate financial ratios
print("\nCalculating financial ratios...")

# Profit Margin
df['Profit Margin (%)'] = (df['Net profit'] / df['Revenue']) * 100

# Expense Ratio
df['Expense Ratio (%)'] = (df['Expenses'] / df['Revenue']) * 100

# Revenue Growth YoY
df['Revenue Growth (%)'] = df['Revenue'].pct_change() * 100

# Profit Growth YoY
df['Profit Growth (%)'] = df['Net profit'].pct_change() * 100

print("\nHere is your financial analysis:")
print(df)

import matplotlib.pyplot as plt

# Create a figure with 3 subplots
fig, axs = plt.subplots(1, 3, figsize=(15, 4))

# Graph 1: Revenue Trend
axs[0].plot(df['Year'], df['Revenue'], marker='o')
axs[0].set_title("Revenue Trend")
axs[0].set_xlabel("Year")
axs[0].set_ylabel("Revenue")
axs[0].grid(True)

# Graph 2: Net Profit Trend
axs[1].plot(df['Year'], df['Net profit'], marker='o')
axs[1].set_title("Net Profit Trend")
axs[1].set_xlabel("Year")
axs[1].set_ylabel("Net Profit")
axs[1].grid(True)

# Graph 3: Profit Margin
axs[2].bar(df['Year'], df['Profit Margin (%)'])
axs[2].set_title("Profit Margin (%)")
axs[2].set_xlabel("Year")
axs[2].set_ylabel("Profit Margin")

plt.tight_layout()
plt.show()

# Step 9: Export financial analysis to CSV
output_file = "output/financial_analysis.csv"
df.to_csv(output_file, index=False)
print(f"\n✅ Financial analysis exported successfully to '{output_file}'")
