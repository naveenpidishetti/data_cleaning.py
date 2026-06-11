
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("C:/Users/navee/OneDrive/Desktop/Task-1/Electric_Vehicle_Population_Data (1).csv")
print("="*50)
print("DATASET OVERVIEW")
print("="*50)

print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

if "Electric Range" in df.columns:
    df["Electric Range"] = df["Electric Range"].fillna(
        df["Electric Range"].median()
    )

if "Legislative District" in df.columns:
    df["Legislative District"] = df["Legislative District"].fillna(
        df["Legislative District"].mode()[0]
    )

categorical_cols = [
    "County",
    "City",
    "Electric Utility",
    "Vehicle Location"
]

for col in categorical_cols:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")

df["County"] = df["County"].str.title()
df["City"] = df["City"].str.title()
df["Make"] = df["Make"].str.upper()

CURRENT_YEAR = 2025

df["Vehicle Age"] = CURRENT_YEAR - df["Model Year"]


print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nFinal Dataset Shape:")
print(df.shape)


df.to_csv("Cleaned_Electric_Vehicle_Data.csv", index=False)

print("\nCleaned dataset saved successfully!")


top_make = df["Make"].value_counts().head(10)

plt.figure(figsize=(10,6))
top_make.plot(kind="bar")
plt.title("Top 10 Electric Vehicle Manufacturers")
plt.xlabel("Manufacturer")
plt.ylabel("Number of Vehicles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Top_10_EV_Manufacturers.png")
plt.show()

ev_type = df["Electric Vehicle Type"].value_counts()

plt.figure(figsize=(7,7))
plt.pie(
    ev_type,
    labels=ev_type.index,
    autopct="%1.1f%%"
)
plt.title("Electric Vehicle Type Distribution")
plt.tight_layout()
plt.savefig("EV_Type_Distribution.png")
plt.show()

print("\nGraphs generated successfully!")