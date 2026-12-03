# Day 2 – Missing Values Imputation

## Objective
Identify missing values, calculate standard deviation, and apply forward-fill and backward-fill strategies.

## Tools
Python, Pandas, NumPy.

## Run on Windows PowerShell
```powershell
python -m venv impute_env
.\\impute_env\\Scripts\\Activate.ps1
pip install -r requirements.txt
python missing_values_imputation.py
```

## Methods
- `isnull().sum()` counts missing values.
- `std()` calculates sample standard deviation.
- `ffill()` fills from the previous available value.
- `bfill()` fills from the next available value.

## Outputs
The script creates `original_dirty_dataset.csv`, `forward_filled_dataset.csv`, and `backward_filled_dataset.csv`.

Forward/backward fill are most suitable when row order has meaning, such as time-series data. Always assess whether carrying adjacent values is appropriate.
