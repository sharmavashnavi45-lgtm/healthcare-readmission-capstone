# healthcare-readmission-capstone
End-to-end Python data validation, clinical feature engineering, balanced ML pipeline, pytest suite, and Streamlit dashboard for 30-day hospital readmission &amp; patient flow analytics.python pandas scikit-learn streamlit pytest machine-learning healthcare-analytics
# Healthcare Readmission & Patient Flow Analytics

**Author:** Vaishnavi Sharma | **Roll No.:** `2601060106`  
**Tech Stack:** Python, pandas, scikit-learn, Streamlit, pytest

An end-to-end machine learning and visual analytics capstone project focused on predicting unplanned **30-day hospital readmissions** across **1,500 encounters** and **5 clinical wards**, while surfacing departmental patient flow and bed-occupancy insights.

---

## Key Objectives & Clinical Highlights

- **Data Quality Gate:** Deduplicates encounter records, enforces schema checks, and clips invalid lengths of stay (`length_of_stay_days`) to `[1, 60]` days.
- **Clinical Feature Engineering:** Derives baseline utilization totals, acute visit ratios, daily medication and lab intensity, extended-stay indicators (`>= 7` days), and high prior-inpatient flags.
- **Balanced Classification & Benchmarking:** Trains leak-free `ColumnTransformer` + class-weighted pipelines evaluated using **ROC-AUC** and **F1-Score**, exporting the top model via `joblib`.
- **Interactive Analytics Dashboard:** Built with Streamlit (Port `8501`) to filter clinical wards and inspect readmission rates, utilization escalation, and average stay by admission type.
- **High-Risk & Bed-Flow Insights:**
  - Patients with **3+ prior inpatient visits** show markedly higher 30-day readmission risk (~41%–49% in report benchmarks), making them strong candidates for post-discharge follow-ups.
  - **Emergency** admissions average longer inpatient stays (~8.2 days) than **Elective** admissions (~5.1 days), highlighting acute intake impact on ward capacity.

---

## Project Structure

```text
healthcare-readmission-capstone/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   └── processed/
│       ├── hospital_encounters_validated.csv
│       └── ml_ready_encounters.csv
├── models/
│   └── readmission_pipeline.joblib
├── src/
│   ├── __init__.py
│   ├── ingest_validate.py
│   ├── features.py
│   └── pipeline.py
├── dashboards/
│   └── app.py
└── tests/
    └── test_pipeline.py







# 1. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run data ingestion & validation
python3 src/ingest_validate.py

# 4. Run clinical feature engineering
python3 src/features.py

# 5. Train models & save best pipeline
python3 src/pipeline.py

# 6. Run unit tests
pytest -v

# 7. Launch Streamlit dashboard
streamlit run dashboards/app.py --server.port 8501
Model Benchmarks & TestingExperiment / CheckDetailsKey Metricexp_1_logistic_balancedLogistic Regression (class_weight="balanced")ROC-AUC: 0.6842 | F1: 0.5418exp_2_random_forest_balancedRandom Forest, 200 trees (class_weight="balanced")ROC-AUC: 0.6615 | F1: 0.5190Unit Test Suite (pytest -v)Stay clipping, feature & NaN checks, pipeline inference3 passed
