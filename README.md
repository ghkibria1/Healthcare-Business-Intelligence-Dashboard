# Healthcare Business Intelligence Dashboard

A complete, recruiter-friendly portfolio project built with **Python, Streamlit, Pandas, Plotly and SQL**.

## What this project demonstrates

- Healthcare operational KPI reporting
- Data loading, cleaning and transformation with Pandas
- SQL aggregation and business analysis
- Interactive filters for dates, departments and visit types
- Executive KPIs, trends, department comparisons and financial summaries
- Export of filtered data to CSV

## Important data note

The included dataset is **fully synthetic** and created for demonstration. It does not contain real patient records and must not be represented as data from Dhaka National Medical College or any other real hospital. The simulated readmission indicator is not clinically validated.

## Dashboard preview/features

The app displays:
1. Total encounters
2. Average waiting time
3. Admission rate
4. Average satisfaction score
5. Total charges (GBP)
6. Monthly encounter trend
7. Department encounter volumes
8. Average waiting time by department
9. Visit type mix
10. Charges and satisfaction by department
11. Department summary table
12. Filtered CSV download

## Run locally

You need Python 3.10 or newer.

### Windows
```bash
cd healthcare_bi_dashboard
py -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux
```bash
cd healthcare_bi_dashboard
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The dashboard will open in your browser, normally at `http://localhost:8501`.

## Project structure

```text
healthcare_bi_dashboard/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── healthcare_encounters.csv
└── sql/
    └── analysis_queries.sql
```

## Data dictionary

| Field | Description |
|---|---|
| encounter_id | Synthetic unique encounter identifier |
| visit_date | Encounter date |
| department | Hospital department |
| age | Patient age (synthetic) |
| gender | Synthetic gender category |
| visit_type | Emergency, Outpatient or Inpatient |
| waiting_time_minutes | Simulated waiting time |
| length_of_stay_days | Simulated inpatient length of stay; zero for non-inpatient |
| admitted | Simulated admission flag |
| readmitted_30d | Simulated 30-day readmission indicator |
| total_charge_gbp | Simulated encounter charge in GBP |
| satisfaction_score | Simulated satisfaction score from 1 to 5 |

## Suggested project methodology

1. **Business problem:** Management needs a consolidated view of operational activity, patient flow, patient experience and charges.
2. **Data preparation:** Load the synthetic encounter data, validate dates and categories, and derive a reporting month.
3. **Analysis:** Use SQL and Pandas to calculate encounter volumes, waiting times, admission rates, satisfaction and charges.
4. **Visualisation:** Present KPI cards, trends and department comparisons in an interactive dashboard.
5. **Business interpretation:** Identify departments or periods that merit further operational investigation. Do not infer causation from this synthetic dataset.

## Portfolio improvements you can add

- Replace CSV input with a SQL Server database connection.
- Add role-based access and authentication before any real deployment.
- Add a date/calendar dimension and star schema for Power BI.
- Build a Power BI version using the same measures.
- Add unit tests and data-quality checks.
- Create a GitHub repository with screenshots and a short walkthrough video.

## LinkedIn project description (adapt after running and validating)

**Healthcare Business Intelligence Dashboard | Python, SQL, Streamlit, Power BI-style Analytics**

Designed and developed an interactive healthcare BI dashboard using Python, Pandas, Plotly and SQL. The project uses a synthetic hospital encounter dataset to demonstrate KPI reporting across operational activity, waiting times, admission patterns, patient satisfaction and financial indicators.

Implemented date, department and visit-type filters; monthly trend analysis; department comparisons; SQL analytical queries; and downloadable filtered data. The project demonstrates an end-to-end BI workflow from data preparation and analysis to interactive reporting and management-focused visualisation.

**Note:** State clearly that the data is synthetic and this is an independent portfolio project.
