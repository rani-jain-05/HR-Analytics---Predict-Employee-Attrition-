# 🧠 HR Analytics — Employee Attrition Prediction

> **Predict, Explain, and Prevent Employee Turnover using Machine Learning**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3-orange?logo=scikit-learn)](https://scikit-learn.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)](https://powerbi.microsoft.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 📌 Project Overview

Employee attrition costs organisations 50–200% of an employee's annual salary in recruitment and productivity loss. This project builds a complete HR analytics pipeline to:

- Identify the **root causes** of employee resignation
- **Predict** which employees are at risk of leaving
- **Explain** model predictions using feature importance & SHAP-style analysis
- Recommend **data-driven retention strategies**

---

## 🗂️ Repository Structure

```
hr-attrition-analytics/
│
├── 📊 data/
│   └── hr_data.csv                        # Synthetic HR dataset (1,470 records)
│
├── 🐍 src/
│   ├── hr_attrition_analysis.py           # Main EDA + Model training script
│   ├── generate_suggestions_pdf.py        # Generates prevention suggestions PDF
│   └── generate_project_report.py        # Generates 2-page project report PDF
│
├── 📈 outputs/
│   ├── fig1_overview.png                  # Attrition overview charts
│   ├── fig2_salary_overtime.png           # Compensation & overtime analysis
│   ├── fig3_age_promotion.png             # Demographics & career progression
│   ├── fig4_heatmaps.png                  # Satisfaction heatmaps
│   ├── fig5_confusion_matrices.png        # Model confusion matrices
│   ├── fig6_roc_curves.png               # ROC-AUC comparison
│   ├── fig7_feature_importance.png        # Feature importance plots
│   ├── fig8_shap_style_effects.png        # SHAP-style effect analysis
│   └── model_accuracy_report.txt         # Detailed model metrics
│
├── 📄 reports/
│   ├── HR_Analytics_Project_Report.pdf    # 2-page project report
│   └── attrition_prevention_suggestions.pdf  # Detailed prevention guide
│
├── 📊 powerbi/
│   └── HR_Attrition_Dashboard.md         # Power BI dashboard design guide
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites
```bash
Python >= 3.9
pip install -r requirements.txt
```

### Run the Full Pipeline
```bash
# 1. Clone the repository
git clone https://github.com/your-username/hr-attrition-analytics.git
cd hr-attrition-analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run EDA + model training (generates all charts + accuracy report)
python src/hr_attrition_analysis.py

# 4. Generate the prevention suggestions PDF
python src/generate_suggestions_pdf.py

# 5. Generate the 2-page project report
python src/generate_project_report.py
```

---

## 📊 Dataset Features

| Feature | Type | Description |
|---|---|---|
| Age | Numeric | Employee age (18–60) |
| Department | Categorical | Sales, R&D, HR, Finance, IT, Marketing |
| SalaryBand | Ordinal | Low / Medium / High / Very High |
| YearsAtCompany | Numeric | Total tenure in years |
| YearsSinceLastPromotion | Numeric | Career stagnation indicator |
| OverTime | Binary | 1 = works overtime regularly |
| JobSatisfaction | Ordinal | 1 (Low) to 4 (High) |
| WorkLifeBalance | Ordinal | 1 (Low) to 4 (High) |
| DistanceFromHome | Numeric | Commute distance in km |
| NumCompaniesWorked | Numeric | Job-hopping indicator |
| **Attrition** | **Target** | **1 = Left, 0 = Stayed** |

---

## 🤖 Models & Performance

| Model | Accuracy | AUC-ROC | Notes |
|---|---|---|---|
| Logistic Regression | 67.3% | **0.632** | Better probability calibration |
| Decision Tree (d=6) | 73.5% | 0.543 | More interpretable rules |

> ⚠️ Class imbalance handled via `class_weight='balanced'`

---

## 📈 Key Findings

| Attrition Driver | Risk Group | Attrition Rate |
|---|---|---|
| Overtime | Working OT | ~38% |
| Salary | Low band | ~35% |
| Promotion | >5 yrs stagnant | ~30% |
| Job Satisfaction | Score 1 | ~28% |
| Age | 18–25 | ~25% |
| Distance | >20 km | ~22% |

---

## 📊 Power BI Dashboard

The `powerbi/HR_Attrition_Dashboard.md` file contains:
- Dashboard layout design with 6 panels
- All required DAX measures
- Data model relationships
- Filter and slicer configurations

**Dashboard Panels:**
1. KPI Summary Cards (Total Employees, Attrition Count, Rate, Avg Tenure)
2. Department-wise Attrition Funnel
3. Salary Band Risk Matrix
4. Satisfaction Score Heatmap
5. Age & Tenure Distribution
6. Attrition Prediction Risk Table

---

## 🛡️ Prevention Recommendations

Top 6 evidence-based recommendations (detailed in PDF):

1. **Limit overtime** — enforce max 10 hrs/month cap
2. **Revise salary bands** — benchmark to market median annually
3. **Accelerate promotions** — no employee > 3 years without review
4. **Improve satisfaction** — quarterly pulse surveys + 1-on-1s
5. **Invest in early careers** — mentorship + learning budgets
6. **Department interventions** — tailored programmes for Sales & HR

---

## 📁 Deliverables Checklist

- [x] Python EDA scripts with 8 visualisation charts
- [x] Logistic Regression model (Accuracy: 67.3%, AUC: 0.632)
- [x] Decision Tree model (Accuracy: 73.5%)
- [x] Confusion matrices + ROC curves
- [x] Feature importance + SHAP-style plots
- [x] Model accuracy report (`.txt`)
- [x] Attrition prevention suggestions (`.pdf`)
- [x] Power BI dashboard design guide
- [x] 2-page project report PDF
- [x] HR dataset CSV

---

## 📜 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

## 👤 Author

**Your Name**  
Data Science | HR Analytics | Machine Learning  
[LinkedIn](https://linkedin.com) · [GitHub](https://github.com/your-username)

---

*Built with Python, Scikit-learn, Seaborn, ReportLab, and Power BI*
