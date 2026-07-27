import pandas as pd

print("Loading raw job market data...")
df = pd.read_csv("raw_job_market_data.csv")

# Define the technical skills we want to extract
skills = ['SQL', 'Python', 'Power BI', 'Tableau', 'Excel', 'R', 'Machine Learning']

# Create individual boolean columns for each skill (1 if present, 0 if not)
print("Extracting key skills from descriptions...")
for skill in skills:
    column_name = f'skill_{skill.lower().replace(" ", "_")}'
    df[column_name] = df['description'].str.contains(skill, case=False, na=False).astype(int)

# Clean location names (e.g., ensure Remote or single city names are clean)
df['location'] = df['location'].apply(lambda x: str(x).split(',')[0].strip() if pd.notnull(x) else 'Remote')

# Save the cleaned dataset as a new CSV file
output_file = "cleaned_job_market_data.csv"
df.to_csv(output_file, index=False)

print("--------------------------------------------------")
print(f"Success! Cleaned data saved to '{output_file}'.")
print("Here is a preview of the new skill columns:")
print(df[['title', 'skill_sql', 'skill_python', 'skill_power_bi', 'skill_excel']].head())