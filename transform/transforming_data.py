# Developer: Iris Yuan

'''
Plan:

- Clean up data sets and combine into 1 data set
- Parse the description columns into:
    - GPA Requirements (NA for none)
    - Location Restrictions (Remote, Hybrid, In Person)


'''

import pandas as pd
import re
from nltk.corpus import stopwords

STOP_WORDS = set(stopwords.words("english"))
COMMON_JOB_DESC_WORDS = {
    "job", "summary", "internship", "intern",
    "program", "role", "position", "description",
    "responsibilities", "qualifications", "requirements", "preferred",
    "required", "candidate", "candidates", "applicant", 
    "applicants", "apply", "opportunity", "equal",
    "employer", "company", "team", "work",
    "working","offers", "offer", "help"
}
STOP_WORDS = STOP_WORDS.union(COMMON_JOB_DESC_WORDS)

jobs = pd.read_csv("../data/all_job_postings_test.csv")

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
jobs["has_GPA"] = jobs["GPA"].notna() # True if job contains a GPA minimum


def find_work_local(desc):
    '''
    Takes the description column and use string operations to find
    whether the job requires in-person, hybrid, remote, or flexible work scheduling.

    Input: A large string
    Output: String value
    '''
    if not isinstance(desc, str):
    # if the description is not a string, return not specified
        return "not specified"

    work_locals = {
                    "flexible" : r"\bflexible\b",
                    "in-person" : r"\bin[\s-]person\b|\bon[\s-]site\b|\bonsite\b",
                    "hybrid" : r"\bhybrid\b",
                    "remote" : r"\bremote\b"
                    }

    matches = [label for label, pat in work_locals.items() if re.search(pat, desc, re.IGNORECASE)]

    # If the description is not matching the words, return "not specified"
    return matches if matches else ["not specified"]

# Note: the jobs without a clear location restriction is left as Null values
jobs["location_restriction"] = jobs["description"].apply(find_work_local)

'''
Text standardization for the description columns:
    - lowercase everything
    - remove stop words
    - remove special chars
    - match and remove mentions of company name
'''

def standardize_desc(company_name, desc):
    if not isinstance(desc, str):
        # checks if the description is a string
        return ""

    if not isinstance(company_name, str):
        # checks if company name is a string
        return ""

    text = desc
    # convert all text to lower case
    text = text.lower() 
    company_name = company_name.lower()

    # removing the company names from the job description
    pattern = r"\b" + re.escape(company_name) + r"\b"
    text = re.sub(pattern, " ", text)

    # protect common tech symbols like C++ or C# before stripping special characters
    text = re.sub(r"\bc\+\+(?!w)", " cpp ", text)
    text = re.sub(r"\bc#(?!w)", " csharp ", text)
    text = re.sub(r"\.net\b", " dotnet ", text)

    # removing the rest of the special characters (including punctuation)
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # removing the stop words
    words = [word for word in text.split() if word not in STOP_WORDS]

    return " ".join(words)

jobs["description"] = jobs.apply(
    lambda row: standardize_desc(row["company_name"], row["description"]),
    axis = 1
)

# updating the csv file
jobs.to_csv("../data/all_job_postings.csv", index=False)
