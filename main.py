import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy import stats

# 1. Load data
df = pd.read_csv("student_performance.csv")

print("Columns:")
print(df.columns)

print("\nFirst rows:")
print(df.head())

print("\nInfo:")
print(df.info())


# 2. Clean data
df = df.drop_duplicates()
df = df.dropna()

df.columns = df.columns.str.strip()

print("\nAfter cleaning:")
print(df.info())


# 3. Descriptive statistics
print("\nMean")
print(df.mean(numeric_only=True))

print("\nVariance")
print(df.var(numeric_only=True))

print("\nStandard deviation")
print(df.std(numeric_only=True))
