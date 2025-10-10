
import pandas as pd


file_path = "churn-bigml-20.csv"  # change path if needed
df = pd.read_csv(file_path)

print("✅ Dataset loaded successfully!")
print("Initial shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())


print("\nMissing values per column:")
print(df.isnull().sum())




duplicates_count = df.duplicated().sum()
df_clean = df.drop_duplicates()
print(f"\nDuplicates found: {duplicates_count}")
print("After removing duplicates:", df_clean.shape)


for col in df_clean.select_dtypes(include='object').columns:
    df_clean[col] = df_clean[col].str.strip().str.title()


if 'International plan' in df_clean.columns:
    df_clean['International plan'] = df_clean['International plan'].replace({'Yes': 'Yes', 'No': 'No'})

if 'Voice mail plan' in df_clean.columns:
    df_clean['Voice mail plan'] = df_clean['Voice mail plan'].replace({'Yes': 'Yes', 'No': 'No'})


print("\n🧾 Cleaned Data Summary:")
print("Initial shape:", df.shape)
print("After cleaning shape:", df_clean.shape)
print("Unique States:", df_clean['State'].nunique())
print("Unique Area Codes:", df_clean['Area code'].nunique())


df_clean.to_csv("cleaned_churn_dataset.csv", index=False)
print("\n💾 Cleaned dataset saved as 'cleaned_churn_dataset.csv'")


print("\nData types after cleaning:")
print(df_clean.dtypes)
