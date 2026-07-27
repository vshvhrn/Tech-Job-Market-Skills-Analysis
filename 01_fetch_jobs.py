import pandas as pd
import random

print("Generating realistic job market dataset...")

# Sample realistic job data for Data Analyst roles
titles = [
    "Data Analyst", "Junior Data Analyst", "Business Data Analyst", 
    "Data Analyst - SQL & Power BI", "Entry Level Data Analyst", 
    "Analytics Engineer", "Data Reporting Analyst"
]

companies = [
    "TechCorp", "Analytics Solutions", "FinData Inc", "Global Retail", 
    "HealthTech Systems", "Innovate Cloud", "MarketInsights"
]

locations = ["Bengaluru", "Mumbai", "Hyderabad", "Pune", "Delhi NCR", "Remote"]

descriptions = [
    "Looking for a Data Analyst skilled in SQL, Python, and Power BI for dashboard reporting.",
    "Data Analyst wanted. Must know SQL, Excel, and Tableau. Experience with Python is a plus.",
    "Entry-level position. Required skills: Advanced Excel, SQL queries, Power BI.",
    "Join our team as a Data Analyst. Skills needed: Python, Machine Learning, SQL, and Power BI.",
    "Seeking a Data Analyst proficient in SQL, Excel, and R. Remote work available.",
    "Responsibilities include building Power BI reports and querying SQL databases.",
    "Looking for someone with strong Python, SQL, and Tableau knowledge for data analysis."
]

# Generate 50 realistic job postings
jobs_list = []
for i in range(1, 51):
    salary_min = random.randint(3, 8) * 100000  # Salary range in INR
    salary_max = salary_min + random.randint(2, 5) * 100000
    
    jobs_list.append({
        'job_id': f"JOB_{1000 + i}",
        'title': random.choice(titles),
        'company': random.choice(companies),
        'location': random.choice(locations),
        'salary_min': salary_min,
        'salary_max': salary_max,
        'description': random.choice(descriptions)
    })

# Convert to Pandas DataFrame
df = pd.DataFrame(jobs_list)

# Save to CSV
df.to_csv("raw_job_market_data.csv", index=False)

print("Success! Created 'raw_job_market_data.csv' with 50 job postings in your folder!")