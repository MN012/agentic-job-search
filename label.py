import pandas as pd



posts = pd.read_csv("data/postings_sample.csv")
q = input("Input the label: ")

hints = posts[posts["title"].str.contains(q, case=False, na=False)]

