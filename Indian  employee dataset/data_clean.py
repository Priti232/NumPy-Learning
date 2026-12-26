
# Importing necessary libraries
import pandas as pd
import numpy as np

# Loading the dataset
df = pd.read_csv(
    r"S:\PRITY'S FILES\study files\Numpy\Indian  employee dataset\indian_employee_data (1) - indian_employee_data (1).csv"
)

# Removing extra spaces from column names
df.columns = df.columns.str.strip()

# Displaying column names
print("Column Names:")
print(df.columns.tolist())

# Checking dataset
print("\nFirst 5 rows:")
print(df.head())

# Checking missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Handling infinite values
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Identifying salary column automatically
salary_col = next(
    (col for col in df.columns if col.strip().lower() == "salary (inr)"
     or col.strip().lower() == "salary(inr)"),
    None
)

if salary_col is None:
    raise ValueError("Salary column not found! Check the column names printed above.")

print("\nSalary column found:", salary_col)

# Converting salary into numeric format
df[salary_col] = pd.to_numeric(df[salary_col], errors='coerce')

# Replacing negative salary with mean of valid salaries
salary_mean = df.loc[df[salary_col] >= 0, salary_col].mean()

df.loc[df[salary_col] < 0, salary_col] = salary_mean

# Filling missing salary values
df[salary_col] = df[salary_col].fillna(salary_mean)

# Filling missing performance ratings with median
if 'Performance Rating' in df.columns:
    df['Performance Rating'] = pd.to_numeric(
        df['Performance Rating'], errors='coerce'
    )

    rating_median = df['Performance Rating'].median()

    df['Performance Rating'] = df['Performance Rating'].fillna(
        rating_median
    )

# Filling remaining missing numeric values
numeric_cols = df.select_dtypes(include=np.number).columns

df[numeric_cols] = df[numeric_cols].fillna(
    df[numeric_cols].mean()
)

# Calculating salary mean and standard deviation
salary_mean = df[salary_col].mean()
salary_std = df[salary_col].std()

lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

print("\nLower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

# Removing salary outliers
df = df[
    (df[salary_col] >= lower_bound) &
    (df[salary_col] <= upper_bound)
].copy()

# Checking final dataset
print("\nFinal Dataset:")
print(df.head())

print("\nFinal Shape:", df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Exporting cleaned dataset
df.to_csv("cleaned_indian_employee_data.csv", index=False)

print('\nData cleaning completed successfully! Saved as"cleaned_indian_employee_data.csv" ')

