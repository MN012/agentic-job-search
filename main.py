import pandas as pd

posts = pd.read_csv("archive/postings.csv")
print(posts.columns.tolist())

pattern = "machine learning|ml engineer|data scien|software engineer|intern|ai "
tech = posts[posts["title"].str.contains(pattern, case=False, na=False)]
tech = tech.dropna(subset=["description"]).drop_duplicates(subset=["title", "description"])

print(len(tech))
tech = tech.sample(n=min(3000, len(tech)), random_state=42)
tech[["job_id", "title", "company_name", "location", "description"]].to_csv("archive/postings_sample.csv", index=False)
