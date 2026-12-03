# 🏥 HealthFlow AI: 30-Day Hospital Readmission & Patient Flow Analytics

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Pytest-Automated%20Testing-green?style=for-the-badge&logo=pytest&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-purple?style=for-the-badge" />
</p>

> **An end-to-end machine learning and visual analytics capstone project focused on predicting unplanned 30-day hospital readmissions across 1,500 encounters and 5 clinical wards, while surfacing departmental patient flow and bed-occupancy insights.**

---

## 👩‍💻 Author & Details
* **Author:** Vaishnavi Sharma  
* **Roll No.:** 2601060106  
* **Tech Stack:** Python, pandas, scikit-learn, Streamlit, pytest  

---

## ✨ Key Objectives & Clinical Highlights

* 🛡️ **Data Quality Gate:** Deduplicates encounter records, enforces schema checks, and clips invalid lengths of stay (`length_of_stay_days`) to `[1, 60]` days.
* 🧬 **Clinical Feature Engineering:** Derives baseline utilization totals, acute visit ratios, daily medication and lab intensity, extended-stay indicators ($\ge 7$ days), and high prior-inpatient flags.
* ⚖️ **Balanced Classification & Benchmarking:** Trains leak-free `ColumnTransformer` + class-weighted pipelines evaluated using **ROC-AUC** and **F1-Score**, exporting the top model via `joblib`.
* 📊 **Interactive Analytics Dashboard:** Built with **Streamlit** (Port 8501) to filter clinical wards and inspect readmission rates, utilization escalation, and average stay by admission type.

---

## 🚀 High-Risk & Bed-Flow Insights

* 🔴 **Patients with 3+ prior inpatient visits** show markedly higher 30-day readmission risk (~**
