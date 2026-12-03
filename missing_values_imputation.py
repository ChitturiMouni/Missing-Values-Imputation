import pandas as pd
import numpy as np

# Create a sample dirty dataset
data = {
    "Date": pd.date_range("2026-01-01", periods=8),
    "Temperature": [25, np.nan, 27, 28, np.nan, 30, 31, 32],
    "Humidity": [60, 62, np.nan, 65, 67, np.nan, 70, 72],
    "Sales": [100, 120, np.nan, 150, 160, np.nan, 190, 200]
}
df = pd.DataFrame(data)

print("ORIGINAL DIRTY DATASET")
print(df.to_string(index=False))
print("\\nDATASET INFORMATION")
df.info()
print("\\nDESCRIPTIVE STATISTICS")
print(df.describe())

numeric = ["Temperature", "Humidity", "Sales"]
print("\\nMISSING VALUES BY COLUMN")
print(df.isnull().sum())
print("\\nTOTAL MISSING VALUES:", df.isnull().sum().sum())

print("\\nSTANDARD DEVIATION BEFORE IMPUTATION")
print(df[numeric].std())

forward = df.copy()
forward[numeric] = forward[numeric].ffill()
print("\\nAFTER FORWARD FILL")
print(forward.to_string(index=False))
print("\\nMISSING VALUES AFTER FORWARD FILL")
print(forward.isnull().sum())
print("\\nSTANDARD DEVIATION AFTER FORWARD FILL")
print(forward[numeric].std())

backward = df.copy()
backward[numeric] = backward[numeric].bfill()
print("\\nAFTER BACKWARD FILL")
print(backward.to_string(index=False))
print("\\nMISSING VALUES AFTER BACKWARD FILL")
print(backward.isnull().sum())
print("\\nSTANDARD DEVIATION AFTER BACKWARD FILL")
print(backward[numeric].std())

df.to_csv("original_dirty_dataset.csv", index=False)
forward.to_csv("forward_filled_dataset.csv", index=False)
backward.to_csv("backward_filled_dataset.csv", index=False)
print("\\nAll CSV files saved successfully!")
print("MISSING VALUES IMPUTATION COMPLETED!")
