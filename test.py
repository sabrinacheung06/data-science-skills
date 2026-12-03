# Hello this is Iris

'''
Plan:

- Clean up data sets and combine into 1 data set
- Parse the description columns into:
    - Skills
    - Education Requirements (Majors tuple)
    - GPA Requirements (NA for none)
    - Location Restrictions (Remote, Hybrid, In Person)

'''

import numpy as np
import pandas as pd
import sqlite3
import re

jobs = pd.read_csv("all_job_postings.csv")

# Find the GPA Requirements
def find_gpa(desc):
    ''' 
    Takes the description column and use string operations to find 
    the gpa values of each job listing.

    Input: A large string
    Output: Float value
    '''

    # Want to find a float between at most 10 words before and after "GPA"
    pattern = r'(?:\bGPA\b(?:\W+[a-zA-Z]+){0,10}\W+(\d+(?:\.\d+)?))|(?:(\d+(?:\.\d+)?)(?:\W+[a-zA-Z]+){0,10}\W+\bGPA\b)'
   
    match = re.search(pattern, desc, re.IGNORECASE)
    if match:
        GPA = match.group(1) or match.group(2)
        return(float(GPA))
    return None

jobs["GPA"] = jobs["description"].apply(find_gpa)
jobs["has_GPA"] = jobs["GPA"] is not None

GPA_test = jobs["GPA"].dropna()
print(len(GPA_test))

print(sum(jobs["has_GPA"]))