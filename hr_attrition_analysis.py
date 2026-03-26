"""
HR Attrition Analysis - Main Script
Performs EDA, builds classification models, generates visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    classification_report, confusion_matrix,
    accuracy_score, roc_auc_score, roc_curve
)
import warnings
warnings.filterwarnings('ignore')

# ── Styling ──────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.dpi': 150,
})
PALETTE = ['#2563EB', '#DC2626', '#16A34A', '#D97706', '#7C3AED', '#0891B2']
sns.set_palette(PALETTE)

# ═══════════════════════════════════════════════════════════════════════════
# 1. SYNTHETIC DATA GENERATION
# ═══════════════════════════════════════════════════════════════════════════
np.random.seed(42)
N = 1470

departments    = ['Sales', 'R&D', 'HR', 'Finance', 'IT', 'Marketing']
job_roles      = ['Manager', 'Engineer', 'Analyst', 'Executive', 'Specialist', 'Director']
edu_fields     = ['Life Sciences', 'Medical', 'Marketing', 'Technical Degree', 'Other']
salary_bands   = ['Low', 'Medium', 'High', 'Very High']

dept_arr_prob = {'Sales': 0.20, 'HR': 0.22, 'R&D': 0.13, 'Finance': 0.12, 'IT': 0.15, 'Marketing': 0.18}

dept_col   = np.random.choice(departments, N, p=[0.30, 0.25, 0.10, 0.12, 0.13, 0.10])
age        = np.random.normal(36, 9, N).clip(18, 60).astype(int)
salary_col = np.random.choice(salary_bands, N, p=[0.25, 0.35, 0.28, 0.12])
salary_map = {'Low': 1, 'Medium': 2, 'High': 3, 'Very High': 4}
yrs_company = np.random.exponential(7, N).clip(0, 35).astype(int)
yrs_no_promo = np.random.exponential(3, N).clip(0, 15).astype(int)
overtime     = np.random.choice([0, 1], N, p=[0.72, 0.28])
job_sat      = np.random.randint(1, 5, N)
work_life    = np.random.randint(1, 5, N)
dist_home    = np.random.exponential(9, N).clip(1, 30).astype(int)
num_companies= np.random.poisson(2.5, N).clip(0, 9)
perf_rating  = np.random.choice([3, 4], N, p=[0.85, 0.15])

# Attrition probability with realistic drivers
logit = (
    -2.5
    + 0.03 * (36 - age)
    - 0.6 * np.array([salary_map[s] for s in salary_col])
    + 0.15 * yrs_no_promo
    + 0.9 * overtime
    - 0.25 * job_sat
    - 0.15 * work_life
    + 0.04 * dist_home
    + 0.15 * num_companies
    + np.array([dept_arr_prob[d] * 3 - 0.5 for d in dept_col])
)
prob_attrition = 1 / (1 + np.exp(-logit))
attrition = (np.random.rand(N) < prob_attrition).astype(int)

df = pd.DataFrame({
    'Age': age,
    'Department': dept_col,
    'JobRole': np.random.choice(job_roles, N),
    'EducationField': np.random.choice(edu_fields, N),
    'SalaryBand': salary_col,
    'YearsAtCompany': yrs_company,
    'YearsSinceLastPromotion': yrs_no_promo,
    'OverTime': overtime,
    'JobSatisfaction': job_sat,
    'WorkLifeBalance': work_life,
    'DistanceFromHome': dist_home,
    'NumCompaniesWorked': num_companies,
    'PerformanceRating': perf_rating,
    'Attrition': attrition
})

df.to_csv('/home/claude/hr_data.csv', index=False)
print(f"Dataset shape: {df.shape}")
print(f"Attrition rate: {df['Attrition'].mean():.1%}\n")

# ═══════════════════════════════════════════════════════════════════════════
# 2. EDA VISUALIZATIONS
# ═══════════════════════════════════════════════════════════════════════════

def save_fig(name):
    plt.tight_layout()
    plt.savefig(f'/home/claude/{name}.png', bbox_inches='tight', dpi=150)
    plt.close()
    print(f"  Saved {name}.png")


# --- Fig 1: Overall Attrition Pie + Bar ---
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Employee Attrition Overview', fontsize=16, fontweight='bold', y=1.02)

counts = df['Attrition'].value_counts()
axes[0].pie(counts, labels=['Stayed', 'Left'], colors=['#2563EB', '#DC2626'],
            autopct='%1.1f%%', startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 2})
axes[0].set_title('Overall Attrition Split')

dept_rate = df.groupby('Department')['Attrition'].mean().sort_values(ascending=False)
bars = axes[1].bar(dept_rate.index, dept_rate.values * 100, color=PALETTE, edgecolor='white')
axes[1].set_title('Attrition Rate by Department (%)')
axes[1].set_ylabel('Attrition Rate (%)')
axes[1].set_xlabel('')
for bar, val in zip(bars, dept_rate.values):
    axes[1].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                 f'{val*100:.1f}%', ha='center', va='bottom', fontsize=9)
plt.xticks(rotation=30, ha='right')
save_fig('fig1_overview')


# --- Fig 2: Salary Band & Overtime ---
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Compensation & Overtime Impact', fontsize=16, fontweight='bold')

order = ['Low', 'Medium', 'High', 'Very High']
sal_rate = df.groupby('SalaryBand')['Attrition'].mean().reindex(order) * 100
colors_sal = ['#DC2626', '#D97706', '#2563EB', '#16A34A']
bars = axes[0].bar(sal_rate.index, sal_rate.values, color=colors_sal, edgecolor='white', width=0.6)
axes[0].set_title('Attrition by Salary Band')
axes[0].set_ylabel('Attrition Rate (%)')
for bar, val in zip(bars, sal_rate.values):
    axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                 f'{val:.1f}%', ha='center', va='bottom', fontsize=10)

ot_data = df.groupby(['OverTime', 'Attrition']).size().unstack(fill_value=0)
ot_data.index = ['No Overtime', 'Overtime']
ot_pct = ot_data.div(ot_data.sum(axis=1), axis=0) * 100
ot_pct.plot(kind='bar', ax=axes[1], color=['#2563EB', '#DC2626'], edgecolor='white', width=0.6)
axes[1].set_title('Attrition by Overtime Status')
axes[1].set_ylabel('Percentage (%)')
axes[1].set_xlabel('')
axes[1].legend(['Stayed', 'Left'], loc='upper right')
axes[1].tick_params(axis='x', rotation=0)
save_fig('fig2_salary_overtime')


# --- Fig 3: Age Distribution + Years Since Promotion ---
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Demographics & Career Progression', fontsize=16, fontweight='bold')

for val, color, label in [(0, '#2563EB', 'Stayed'), (1, '#DC2626', 'Left')]:
    subset = df[df['Attrition'] == val]['Age']
    axes[0].hist(subset, bins=20, alpha=0.65, color=color, label=label, edgecolor='white')
axes[0].set_title('Age Distribution by Attrition')
axes[0].set_xlabel('Age')
axes[0].set_ylabel('Count')
axes[0].legend()

promo_rate = df.groupby('YearsSinceLastPromotion')['Attrition'].mean() * 100
axes[1].plot(promo_rate.index, promo_rate.values, color='#DC2626', linewidth=2.5, marker='o', markersize=5)
axes[1].fill_between(promo_rate.index, promo_rate.values, alpha=0.15, color='#DC2626')
axes[1].set_title('Attrition Rate vs Years Since Last Promotion')
axes[1].set_xlabel('Years Since Last Promotion')
axes[1].set_ylabel('Attrition Rate (%)')
save_fig('fig3_age_promotion')


# --- Fig 4: Job Satisfaction & Work-Life Balance Heatmap ---
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Satisfaction & Balance Heatmap Analysis', fontsize=16, fontweight='bold')

pivot = df.pivot_table(values='Attrition', index='JobSatisfaction',
                        columns='WorkLifeBalance', aggfunc='mean') * 100
sns.heatmap(pivot, annot=True, fmt='.1f', cmap='RdYlGn_r', ax=axes[0],
            linewidths=0.5, cbar_kws={'label': 'Attrition Rate (%)'})
axes[0].set_title('Attrition Rate: Job Sat. vs Work-Life Balance')
axes[0].set_xlabel('Work-Life Balance (1=Low, 4=High)')
axes[0].set_ylabel('Job Satisfaction (1=Low, 4=High)')

dept_sal = df.pivot_table(values='Attrition', index='Department',
                           columns='SalaryBand', aggfunc='mean')[order] * 100
sns.heatmap(dept_sal, annot=True, fmt='.1f', cmap='RdYlGn_r', ax=axes[1],
            linewidths=0.5, cbar_kws={'label': 'Attrition Rate (%)'})
axes[1].set_title('Attrition Rate: Department vs Salary Band')
save_fig('fig4_heatmaps')

# ═══════════════════════════════════════════════════════════════════════════
# 3. MODEL BUILDING
# ═══════════════════════════════════════════════════════════════════════════
le = LabelEncoder()
df_model = df.copy()
for col in ['Department', 'JobRole', 'EducationField', 'SalaryBand']:
    df_model[col] = le.fit_transform(df_model[col])

X = df_model.drop('Attrition', axis=1)
y = df_model['Attrition']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

# Logistic Regression
lr = LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42)
lr.fit(X_train_sc, y_train)
lr_pred  = lr.predict(X_test_sc)
lr_proba = lr.predict_proba(X_test_sc)[:, 1]

# Decision Tree
dt = DecisionTreeClassifier(max_depth=6, min_samples_split=20, class_weight='balanced', random_state=42)
dt.fit(X_train, y_train)
dt_pred  = dt.predict(X_test)
dt_proba = dt.predict_proba(X_test)[:, 1]

lr_acc = accuracy_score(y_test, lr_pred)
dt_acc = accuracy_score(y_test, dt_pred)
lr_auc = roc_auc_score(y_test, lr_proba)
dt_auc = roc_auc_score(y_test, dt_proba)

print(f"Logistic Regression — Accuracy: {lr_acc:.3f} | AUC: {lr_auc:.3f}")
print(f"Decision Tree       — Accuracy: {dt_acc:.3f} | AUC: {dt_auc:.3f}")

# ═══════════════════════════════════════════════════════════════════════════
# 4. MODEL EVALUATION VISUALIZATIONS
# ═══════════════════════════════════════════════════════════════════════════

# --- Fig 5: Confusion Matrices ---
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Model Confusion Matrices', fontsize=16, fontweight='bold')

for ax, pred, title in [(axes[0], lr_pred, f'Logistic Regression\n(Acc={lr_acc:.3f})'),
                         (axes[1], dt_pred, f'Decision Tree\n(Acc={dt_acc:.3f})')]:
    cm = confusion_matrix(y_test, pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax,
                xticklabels=['Stayed', 'Left'], yticklabels=['Stayed', 'Left'],
                linewidths=1, cbar=False)
    ax.set_title(title)
    ax.set_ylabel('Actual')
    ax.set_xlabel('Predicted')
save_fig('fig5_confusion_matrices')


# --- Fig 6: ROC Curves ---
fig, ax = plt.subplots(figsize=(8, 6))
for proba, label, color in [(lr_proba, f'Logistic Regression (AUC={lr_auc:.3f})', '#2563EB'),
                              (dt_proba, f'Decision Tree (AUC={dt_auc:.3f})', '#DC2626')]:
    fpr, tpr, _ = roc_curve(y_test, proba)
    ax.plot(fpr, tpr, color=color, linewidth=2.5, label=label)
ax.plot([0, 1], [0, 1], 'k--', linewidth=1, alpha=0.5, label='Random Classifier')
ax.fill_between(*roc_curve(y_test, lr_proba)[:2], alpha=0.07, color='#2563EB')
ax.set_title('ROC Curve Comparison', fontsize=14, fontweight='bold')
ax.set_xlabel('False Positive Rate')
ax.set_ylabel('True Positive Rate')
ax.legend(loc='lower right')
save_fig('fig6_roc_curves')


# --- Fig 7: Feature Importance ---
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Feature Importance Analysis', fontsize=16, fontweight='bold')

feature_names = X.columns.tolist()

# LR coefficients
lr_coef = pd.Series(np.abs(lr.coef_[0]), index=feature_names).sort_values(ascending=True)
colors_lr = ['#DC2626' if v > lr_coef.median() else '#2563EB' for v in lr_coef.values]
lr_coef.plot(kind='barh', ax=axes[0], color=colors_lr, edgecolor='white')
axes[0].set_title('Logistic Regression\n|Coefficient| Importance')
axes[0].set_xlabel('|Coefficient|')

dt_imp = pd.Series(dt.feature_importances_, index=feature_names).sort_values(ascending=True)
colors_dt = ['#DC2626' if v > dt_imp.median() else '#2563EB' for v in dt_imp.values]
dt_imp.plot(kind='barh', ax=axes[1], color=colors_dt, edgecolor='white')
axes[1].set_title('Decision Tree\nFeature Importance')
axes[1].set_xlabel('Importance Score')
save_fig('fig7_feature_importance')


# --- Fig 8: SHAP-style manual feature effect (manual partial dependence proxy) ---
fig, axes = plt.subplots(2, 3, figsize=(15, 9))
fig.suptitle('SHAP-Style Feature Effect on Attrition Risk', fontsize=16, fontweight='bold')

key_features = ['OverTime', 'SalaryBand', 'YearsSinceLastPromotion',
                 'JobSatisfaction', 'Age', 'DistanceFromHome']

for ax, feat in zip(axes.flatten(), key_features):
    rate = df.groupby(feat)['Attrition'].mean() * 100
    bars = ax.bar(rate.index.astype(str), rate.values,
                  color=[plt.cm.RdYlGn_r(v / 100) for v in rate.values],
                  edgecolor='white', width=0.6)
    ax.set_title(feat.replace('_', ' '), fontweight='bold', fontsize=11)
    ax.set_ylabel('Attrition %')
    for bar, val in zip(bars, rate.values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', va='bottom', fontsize=8)
    ax.tick_params(axis='x', rotation=15)
save_fig('fig8_shap_style_effects')

# ═══════════════════════════════════════════════════════════════════════════
# 5. SAVE ACCURACY REPORT
# ═══════════════════════════════════════════════════════════════════════════
report_lr = classification_report(y_test, lr_pred, target_names=['Stayed', 'Left'])
report_dt = classification_report(y_test, dt_pred, target_names=['Stayed', 'Left'])

with open('/home/claude/model_accuracy_report.txt', 'w') as f:
    f.write("=" * 60 + "\n")
    f.write("HR ATTRITION MODEL — ACCURACY REPORT\n")
    f.write("=" * 60 + "\n\n")
    f.write(f"Dataset Size   : {len(df)} employees\n")
    f.write(f"Training Set   : {len(X_train)} samples\n")
    f.write(f"Test Set       : {len(X_test)} samples\n")
    f.write(f"Attrition Rate : {df['Attrition'].mean():.1%}\n\n")
    f.write("-" * 60 + "\n")
    f.write("LOGISTIC REGRESSION\n")
    f.write("-" * 60 + "\n")
    f.write(f"Accuracy : {lr_acc:.4f}\n")
    f.write(f"AUC-ROC  : {lr_auc:.4f}\n\n")
    f.write(report_lr + "\n\n")
    f.write("Confusion Matrix:\n")
    f.write(str(confusion_matrix(y_test, lr_pred)) + "\n\n")
    f.write("-" * 60 + "\n")
    f.write("DECISION TREE (max_depth=6)\n")
    f.write("-" * 60 + "\n")
    f.write(f"Accuracy : {dt_acc:.4f}\n")
    f.write(f"AUC-ROC  : {dt_auc:.4f}\n\n")
    f.write(report_dt + "\n\n")
    f.write("Confusion Matrix:\n")
    f.write(str(confusion_matrix(y_test, dt_pred)) + "\n\n")
    f.write("=" * 60 + "\n")
    f.write(f"Best Model     : {'Logistic Regression' if lr_auc > dt_auc else 'Decision Tree'}\n")
    f.write(f"Best AUC       : {max(lr_auc, dt_auc):.4f}\n")
    f.write("=" * 60 + "\n")

print("\nModel accuracy report saved.")
print("\nAll visualizations generated successfully!")
