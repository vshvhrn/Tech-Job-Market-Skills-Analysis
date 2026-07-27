import sqlite3
import pandas as pd

# Load the clean dataset
df = pd.read_csv("cleaned_job_market_data.csv")

# 1. Connect to SQLite database (creates 'tech_jobs.db' automatically)
conn = sqlite3.connect("tech_jobs.db")

# 2. Push the dataframe into a SQL table named 'job_postings'
df.to_sql("job_postings", conn, if_exists="replace", index=False)
print("Database created and 'job_postings' table populated successfully!\n")

# 3. Query 1: Calculate total demand for each technical skill
query_skills = """
SELECT 
    SUM(skill_sql) AS SQL_Demand,
    SUM(skill_python) AS Python_Demand,
    SUM(skill_power_bi) AS PowerBI_Demand,
    SUM(skill_tableau) AS Tableau_Demand,
    SUM(skill_excel) AS Excel_Demand
FROM job_postings;
"""

print("=== SQL Query 1: In-Demand Technical Skills ===")
skills_summary = pd.read_sql_query(query_skills, conn)
print(skills_summary.to_string(index=False))
print("\n" + "="*50 + "\n")

# 4. Query 2: Average salary and job count by location
query_location = """
SELECT 
    location, 
    COUNT(*) AS total_jobs,
    ROUND(AVG(salary_min), 0) AS avg_min_salary,
    ROUND(AVG(salary_max), 0) AS avg_max_salary
FROM job_postings
GROUP BY location
ORDER BY total_jobs DESC;
"""

print("=== SQL Query 2: Salary & Job Count by Location ===")
location_summary = pd.read_sql_query(query_location, conn)
print(location_summary.to_string(index=False))

# Close the database connection
conn.close()