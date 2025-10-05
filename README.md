# Somali Youth Engagement Dashboard (Dallas)

A data visualization and analytics project exploring engagement across Somali youth programs in the Dallas area.
This repository includes a **simulated but realistic dataset** (2024–2025) and example analyses in Python.
It is designed to demonstrate skills in data cleaning, analysis, and dashboarding (Power BI / Tableau).

## What this shows
- Data sourcing & cleaning (CSV → processed datasets)
- Exploratory analysis with Python (pandas, matplotlib)
- Simple visuals you can replicate in Power BI or Tableau
- Clear README with instructions & a community impact angle

## Repository structure
```
somali-youth-engagement-dashboard/
├── data/
│   ├── raw/
│   │   └── somali_youth_events_2024_2025.csv
│   └── processed/
│       ├── monthly_attendance.csv
│       └── program_type_avg_satisfaction.csv
├── images/
│   ├── monthly_attendance.png
│   └── avg_satisfaction_by_program_type.png
├── notebooks/
│   └── 01_clean_and_analyze.ipynb   (placeholder)
├── src/
│   └── analyze.py
├── LICENSE
└── README.md
```

## Quickstart (no Power BI required)
1. **Install Python 3.10+** and create a virtual environment (optional).
2. Install required packages:
   ```bash
   pip install pandas matplotlib
   ```
3. Run the analysis script to regenerate processed files and charts:
   ```bash
   python src/analyze.py
   ```

Outputs:
- `data/processed/monthly_attendance.csv`
- `data/processed/program_type_avg_satisfaction.csv`
- `images/monthly_attendance.png`
- `images/avg_satisfaction_by_program_type.png`

## Optional: Build a Power BI or Tableau dashboard
- Import `data/processed/*.csv` and `data/raw/somali_youth_events_2024_2025.csv`.
- Suggested visuals:
  - Line chart: Monthly attendance
  - Bar chart: Average satisfaction by program type
  - Stacked bar: Age bands by event type
  - Map (optional): Events by city
- Add slicers for year, city, and program type.

## Talking points (for interviews)
- **Impact framing:** Show how insights (e.g., free-food correlation with attendance) can inform outreach and budgeting.
- **Data quality:** The dataset is simulated; describe how you'd collect consented, real data in production.
- **Ethics & privacy:** Keep PII out of the dataset; discuss privacy-first analytics in community settings.

## License
MIT
