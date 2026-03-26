# Power BI — HR Attrition Dashboard Design Guide

## Overview
This document describes how to build the HR Attrition Analytics dashboard in Power BI Desktop.

---

## Data Model

### Source Table: `hr_data.csv`
Import the CSV file directly into Power BI. Set the following column data types:

| Column | Data Type |
|---|---|
| Age | Whole Number |
| Department | Text |
| SalaryBand | Text |
| YearsAtCompany | Whole Number |
| YearsSinceLastPromotion | Whole Number |
| OverTime | Whole Number |
| JobSatisfaction | Whole Number |
| WorkLifeBalance | Whole Number |
| DistanceFromHome | Whole Number |
| Attrition | Whole Number |

---

## DAX Measures

Create these measures in a dedicated `_Measures` table:

```dax
Total Employees = COUNTROWS(hr_data)

Attrition Count = SUM(hr_data[Attrition])

Attrition Rate % = 
DIVIDE([Attrition Count], [Total Employees], 0) * 100

Avg Years at Company = AVERAGE(hr_data[YearsAtCompany])

Avg Job Satisfaction = AVERAGE(hr_data[JobSatisfaction])

Retention Rate % = 100 - [Attrition Rate %]

High Risk Employees = 
CALCULATE(
    COUNTROWS(hr_data),
    hr_data[OverTime] = 1,
    hr_data[SalaryBand] = "Low"
)

Attrition by Dept % = 
DIVIDE(
    CALCULATE(SUM(hr_data[Attrition])),
    CALCULATE(COUNTROWS(hr_data)),
    0
) * 100
```

---

## Dashboard Layout (6 Panels)

### Panel 1 — KPI Cards (Top Row)
Four card visuals side by side:
- **Total Employees** → `[Total Employees]`
- **Attrition Count** → `[Attrition Count]`
- **Attrition Rate** → `[Attrition Rate %]` with % format
- **Avg Tenure** → `[Avg Years at Company]`

**Formatting:** Use conditional formatting — red background if Attrition Rate > 15%

---

### Panel 2 — Dept-wise Attrition Bar Chart
- Visual: **Clustered Bar Chart**
- Axis: `Department`
- Values: `[Attrition Rate %]`
- Sort: Descending by value
- Data labels: ON
- Color rule: Red for >18%, Orange for 12–18%, Green for <12%

---

### Panel 3 — Salary Band Risk Matrix
- Visual: **Stacked Column Chart**
- Axis: `SalaryBand` (sort order: Low → Medium → High → Very High)
- Values: `[Attrition Count]`, `[Total Employees]`
- Legend: Attrition vs Retained

---

### Panel 4 — Satisfaction Heatmap
- Visual: **Matrix**
- Rows: `JobSatisfaction`
- Columns: `WorkLifeBalance`
- Values: `[Attrition Rate %]`
- Conditional formatting: Background colour scale (Red → Yellow → Green)

---

### Panel 5 — Age Distribution
- Visual: **Histogram** (use bin grouping on Age)
- Bin size: 5 years
- Color by: `Attrition` (1=Red, 0=Blue)
- Shows overlapping distributions

---

### Panel 6 — Risk Scoring Table
- Visual: **Table**
- Columns: `Department`, `SalaryBand`, `OverTime`, `[Attrition Rate %]`
- Row-level conditional formatting on Attrition Rate
- Sort by Attrition Rate descending

---

## Slicers (Filter Panel)
Add these slicers on the left sidebar:
1. **Department** — Dropdown
2. **SalaryBand** — Tile buttons
3. **OverTime** — Toggle (0/1)
4. **Age Range** — Numeric range slider

---

## Theme Settings
```json
{
  "name": "HR Analytics",
  "dataColors": ["#2563EB", "#DC2626", "#16A34A", "#D97706", "#7C3AED", "#0891B2"],
  "background": "#F8FAFC",
  "foreground": "#1E3A5F",
  "tableAccent": "#2563EB"
}
```

---

## Publication Steps
1. File → Publish → Power BI Service
2. Create a Workspace: "HR Analytics"
3. Schedule data refresh (if using live data)
4. Share with HR stakeholders via row-level security (RLS)
5. Pin key visuals to a shared dashboard

---

*Dashboard designed for HR Business Partners and People Analytics teams.*
