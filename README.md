# Data Scientist Skills

**STA 141B Final Project** · Natalia Rostas, Sabrina Cheung, Iris Yuan, Sanjana Prem Kumar

**Research question:** Which technical skills, languages, and tools appear most often in data science internship postings, and how do they cluster together?

We scraped live data science internship postings from **Indeed** and from company job boards hosted on **Greenhouse**, stored them in SQLite and CSV files, cleaned the descriptions with pandas and regular expressions, and visualized skill demand, GPA requirements, work arrangements, and job locations.

+ **web scraping** (JobSpy, Greenhouse API, BeautifulSoup)
+ **SQL** (SQLite), **data processing** (pandas, regex)
+ **natural language processing** (text standardization, stop words, keyword matching)
+ **visualization** (seaborn, plotnine, plotly, folium)

---

## Repository structure

```
data-science-skills/
├── extract/
│   ├── indeed_scraper_jobspy_beautifulsoup.ipynb   # Step 1: scrape Indeed
│   ├── greenhouse.ipynb                            # Step 2: scrape Greenhouse job boards
│   └── final_combined.ipynb                        # Step 3: merge both sources
├── transform/
│   └── transforming_data.py                        # Step 4: extract GPA / work arrangement, clean text
├── data/
│   ├── indeed_postings.csv                 # raw Indeed postings (100 rows)
│   ├── greenhouse_postings.db              # raw Greenhouse postings, SQLite table `jobs` (81 rows)
│   ├── all_job_postings_test.csv           # merged, uncleaned (181 rows)
│   └── all_job_postings.csv                # merged and cleaned, used for analysis (181 rows)
├── Visualizations.ipynb                    # Step 5: maps and charts
├── job_locations_interactive_map.html      # folium map output
└── STA1141B - Final Report.pdf             # Final Report PDF

```

---

## Setup

Requires Python 3.10+.

```bash
pip install pandas requests beautifulsoup4 python-jobspy nltk geopy requests-cache folium seaborn matplotlib plotly plotnine jupyter