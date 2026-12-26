# Pinterest Trend Analyser

**How can a pet brand get more engagement on Pinterest: what should it post, and who should it post with?**

An end-to-end data analysis project that explores Pinterest pins in Python and turns the findings into an interactive Tableau story.

**[View the interactive dashboard](https://public.tableau.com/app/profile/aastha.singh8875/viz/PinterestPetBrandEngagement/Story1)**

[![Dashboard preview](dashboard/pinterest%20dashboard.png)](https://public.tableau.com/app/profile/aastha.singh8875/viz/PinterestPetBrandEngagement/Story1)

## Project workflow

```
Raw data  →  Exploration (Python)  →  Cleaning  →  Dashboard (Tableau)  →  Action plan
1,000 pins    test the method         910 pins     find patterns          ideas to test
```

## Dataset
- Source: [Bright Data Pinterest sample](https://github.com/luminati-io/Pinterest-dataset-samples/blob/master/Pinterest-posts.csv)
- 1,000 pins with titles, post dates, likes, comments, followers, hashtags and post type.
- 910 pins came from "dog toys" and "cat treats" searches. The engagement analysis uses only these.

## Key metric
A **hit** is a pin with 10 or more likes. Likes are heavily skewed (median 3, average 12, and the top 10% of pins earn 69% of all likes), so the share of hits is more informative than average likes.

## Part 1: Exploratory analysis (Python)
Notebook: `Pinterest trend analyzer.ipynb`

The notebook explores the data and tests whether the method can be trusted.

- **Posting patterns (all 1,000 pins):** weekends had the most pins, and posting was lowest around 07:00–08:00 UTC.
- **Volume is not performance:** weekends did not have the highest hit rate, so no posting day is recommended.
- **Cut-off check:** video and short titles stayed ahead at 5, 10 and 20 likes.
- **Followers check:** followers and likes showed almost no rank correlation (-0.05).

## Part 2: Engagement dashboard (Tableau)
The Tableau story has three pages.

### 1. What to post
| Finding | Evidence | Idea to test |
|---|---|---|
| Video looks promising | 88% hit rate vs 21% for images (only 17 videos) | Post videos and images on the same topics |
| Short titles did better | 29% for up to 30 characters vs about 20% for longer | Compare short and long titles |
| Recipe hashtags stand out | Top three reach 39–43% vs 22% overall | Try easy, homemade treat recipes |

### 2. Who to post with
| Finding | Evidence | Idea to test |
|---|---|---|
| Followers did not guarantee hits | 29% under 1K followers, 19% at 10K–100K, 25% at 100K+ | Judge creators on pin performance |
| Few repeat creators hit consistently | 6 of 67 creators with 3+ pins reached a 50% hit rate | Trial creators before long deals |

### 3. Action plan
Turns the findings into next steps and a simple checklist to use before publishing a pin.

**Interactive features:** hit threshold selector (5, 10 or 20 likes), dog and cat segment filter, and click-to-filter creator pins.

## Tools and skills
- **Python:** Pandas, Matplotlib, Seaborn, Jupyter Notebook
- **Tableau Public:** calculated fields, LOD expressions, parameters, dashboard actions, story design
- **Analysis:** data cleaning, metric design, robustness checks, business recommendations

## Project structure
- `Pinterest trend analyzer.ipynb`: exploratory analysis
- `dashboard/prepare_data.py`: cleans the raw data for Tableau
- `dashboard/pins_clean.csv`: one row per pin
- `dashboard/hashtags_clean.csv`: one row per pin and hashtag
- `dashboard/pinterest dashboard.png`: dashboard preview

## How to run
1. Install the libraries: `pip install pandas matplotlib seaborn jupyter`
2. Open the notebook with `jupyter notebook` and run all cells.
3. To rebuild the Tableau files, download `Pinterest-posts.csv` into the `dashboard` folder, then run `python3 prepare_data.py` from that folder.

## Limitations
- The data is a small public sample and may not represent all of Pinterest.
- It is a single snapshot, so older pins had longer to collect likes and trends over time cannot be measured.
- Findings are associations, not proof of cause. They should be confirmed with A/B tests.
- There is no sales, spend or reach data, so business impact cannot be measured.

## Author
**Aastha Singh**
Aspiring Data Analyst | Python | Excel | Tableau | SQL
