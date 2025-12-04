import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# ✅ Your file path
file_path = r'D:\infosys\fitpulse.xlsx'


# Read Excel file
data = pd.read_excel(file_path)

# Ensure numeric columns are clean
data['Steps'] = pd.to_numeric(data['Steps'], errors='coerce')
data['Heart_Beat_Per_Minute'] = pd.to_numeric(data['Heart_Beat_Per_Minute'], errors='coerce')

# Drop rows with missing values
data = data.dropna(subset=['Steps', 'Heart_Beat_Per_Minute', 'Gender_Code'])

# Calculate correlation between Steps and Heart Rate
correlation = data['Steps'].corr(data['Heart_Beat_Per_Minute'])
print(f"Correlation between Steps and Heart Rate : {correlation:.3f}")

# Group by gender and compute average heart rate
avg_heart_rate = data.groupby('Gender_Code')['Heart_Beat_Per_Minute'].mean().reset_index()

# Assign colors (pink for female, blue for male)
colors = ['pink' if g == 0 else 'lightblue' for g in avg_heart_rate['Gender_Code']]

# Create the bar chart
plt.figure(figsize=(6, 5))
plt.bar(avg_heart_rate['Gender_Code'], avg_heart_rate['Heart_Beat_Per_Minute'], color=colors, width=0.6)

plt.title(f"Average Heart Rate by Gender\nCorrelation between Steps and Heart Rate : {correlation:.3f}")
plt.xlabel("Gender Code (0=Female, 1=Male)")
plt.ylabel("Average Heart Beat per Minute")
plt.ylim(0, max(avg_heart_rate['Heart_Beat_Per_Minute']) + 20)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
