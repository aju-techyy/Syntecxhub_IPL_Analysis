# IPL Data Analysis

A data analysis project built during my Data Science internship at Syntecxhub (Week 4 - Project 2).

This project analyzes IPL match and delivery data across all seasons to uncover team performance trends, top run scorers, strike rates, and toss patterns.

## Dataset

- **matches.csv** — match-level data (teams, winners, toss decisions, seasons)
- **deliveries.csv** — ball-by-ball delivery data (runs, batters, bowlers)

Source: [IPL Complete Dataset on Kaggle](https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020)

## What This Project Does

- Computes team win rates across all IPL seasons
- Identifies the top 10 all-time run scorers
- Calculates strike rates for top batsmen
- Tracks per-season run trends for the top 5 batsmen
- Analyzes toss decision patterns (bat vs field)
- Exports a full visual summary dashboard as a PNG

## Key Insights

1. Rising Pune Supergiant has the highest win rate (62.5%) among all IPL teams, though they played fewer seasons
2. Virat Kohli is the all-time top scorer in IPL history with over 8000 runs
3. AB de Villiers has the best strike rate (145+) among the top 10 run scorers, reflecting his aggressive batting style
4. 64.2% of toss winners chose to field first, showing a clear preference for chasing in modern IPL cricket
5. Kohli's 2016 season stands out as a peak — visually the highest single-season run tally among all top 5 batsmen

## Project Structure

```
IPL Analysis/
    ├── ipl_analysis.py
    ├── requirements.txt
    ├── README.md
    └── .gitignore
```
## How to Run

```bash
# create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# place matches.csv and deliveries.csv in the project folder, then run
python ipl_analysis.py
```

## Libraries Used

- pandas
- matplotlib
- seaborn