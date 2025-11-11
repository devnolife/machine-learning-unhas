"""
Exercise 27.5 - Chapter 27: Introduction to Machine Learning
Dataset: reported_heights
Task: Predict sex using 'type' variable (inclass vs online)
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.metrics import classification_report
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)

print("="*80)
print("EXERCISE 27.5 - CHAPTER 27: INTRODUCTION TO MACHINE LEARNING")
print("="*80)
print()

# ============================================================================
# DATA PREPARATION (Load actual reported_heights dataset)
# ============================================================================

print("Loading dataset from reported_heights.csv...")
dat = pd.read_csv('reported_heights.csv')

# Convert time_stamp to datetime
dat['time_stamp'] = pd.to_datetime(dat['time_stamp'])

# Create 'type' variable based on timestamp
# In-class: January 25, 2016, 8:15-8:30 AM
# Online: Days after January 25, 2016
inclass_start = pd.to_datetime('2016-01-25 08:15:00')
inclass_end = pd.to_datetime('2016-01-25 08:30:00')

dat['type'] = dat['time_stamp'].apply(
    lambda x: 'inclass' if inclass_start <= x <= inclass_end else 'online'
)

# Sort by timestamp
dat = dat.sort_values('time_stamp').reset_index(drop=True)

print("Dataset Info:")
print(f"Total observations: {len(dat)}")
print(f"\nDataset columns: {list(dat.columns)}")
print(f"\nType distribution:")
print(dat['type'].value_counts())
print(f"\nFirst few rows:")
print(dat[['time_stamp', 'sex', 'type']].head(10))
print()

# ============================================================================
# QUESTION 1: Show summary statistics that type is predictive of sex
# ============================================================================

print("="*80)
print("QUESTION 1: Summary Statistics - Is 'type' predictive of 'sex'?")
print("="*80)
print()

# Contingency table
contingency = pd.crosstab(dat['type'], dat['sex'], margins=True)
print("Contingency Table (Type vs Sex):")
print(contingency)
print()

# Proportions by type
print("Proportions by Type:")
proportions = pd.crosstab(dat['type'], dat['sex'], normalize='index')
print(proportions)
print()

# Summary statistics
print("Summary Statistics by Type:")
summary = dat.groupby('type')['sex'].value_counts().unstack(fill_value=0)
print(summary)
print()

# Chi-square test (manual calculation)
from scipy.stats import chi2_contingency

chi2, p_value, dof, expected = chi2_contingency(pd.crosstab(dat['type'], dat['sex']))
print(f"Chi-square test:")
print(f"  Chi-square statistic: {chi2:.4f}")
print(f"  P-value: {p_value:.4f}")
print(f"  Conclusion: {'Type IS predictive of sex' if p_value < 0.05 else 'Type is NOT predictive of sex'}")
print()

# ============================================================================
# QUESTION 2: Use type variable to predict sex
# ============================================================================

print("="*80)
print("QUESTION 2: Predict Sex using Type Variable")
print("="*80)
print()

# Define prediction rule based on the majority class in each type
# Calculate majority sex for each type once (more efficient)
inclass_majority = dat[dat['type'] == 'inclass']['sex'].mode()[0]
online_majority = dat[dat['type'] == 'online']['sex'].mode()[0]

def predict_sex(type_value):
    """
    Prediction rule:
    - If type = 'inclass' -> predict majority class from inclass
    - If type = 'online' -> predict majority class from online
    """
    if type_value == 'inclass':
        return inclass_majority
    else:
        return online_majority

# Apply prediction
dat['y_hat'] = dat['type'].apply(predict_sex)

print("Prediction Rule:")
print(f"  If type = 'inclass' -> predict '{dat[dat['type'] == 'inclass']['sex'].mode()[0]}'")
print(f"  If type = 'online' -> predict '{dat[dat['type'] == 'online']['sex'].mode()[0]}'")
print()

print("Sample predictions:")
print(dat[['type', 'sex', 'y_hat']].head(10))
print()

# ============================================================================
# QUESTION 3: Show confusion matrix
# ============================================================================

print("="*80)
print("QUESTION 3: Confusion Matrix")
print("="*80)
print()

# Create confusion matrix
y_true = dat['sex']
y_pred = dat['y_hat']

cm = confusion_matrix(y_true, y_pred, labels=['Female', 'Male'])

print("Confusion Matrix:")
print(f"{'':12} Predicted Female | Predicted Male")
print(f"{'Actual Female':12} {cm[0,0]:15} | {cm[0,1]:14}")
print(f"{'Actual Male':12} {cm[1,0]:15} | {cm[1,1]:14}")
print()

# Create confusion matrix table
cm_df = pd.DataFrame(cm, 
                     index=['Actual Female', 'Actual Male'],
                     columns=['Predicted Female', 'Predicted Male'])
print("\nConfusion Matrix (DataFrame):")
print(cm_df)
print()

# ============================================================================
# QUESTION 4: Report accuracy using confusionMatrix equivalent
# ============================================================================

print("="*80)
print("QUESTION 4: Accuracy Report")
print("="*80)
print()

# Calculate accuracy
accuracy = accuracy_score(y_true, y_pred)
print(f"Overall Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
print()

# Detailed classification report
print("Classification Report:")
print(classification_report(y_true, y_pred, target_names=['Female', 'Male']))
print()

# ============================================================================
# QUESTION 5: Report Sensitivity and Specificity
# ============================================================================

print("="*80)
print("QUESTION 5: Sensitivity and Specificity")
print("="*80)
print()

# Calculate metrics
# Note: We consider 'Female' as the positive class (as in the original R code)
TN = cm[1, 1]  # True Negative (Male predicted as Male)
FP = cm[1, 0]  # False Positive (Male predicted as Female)
FN = cm[0, 1]  # False Negative (Female predicted as Male)
TP = cm[0, 0]  # True Positive (Female predicted as Female)

# Sensitivity (True Positive Rate / Recall)
sensitivity = TP / (TP + FN) if (TP + FN) > 0 else 0

# Specificity (True Negative Rate)
specificity = TN / (TN + FP) if (TN + FP) > 0 else 0

# Precision (Positive Predictive Value)
precision = TP / (TP + FP) if (TP + FP) > 0 else 0

# F1-Score
f1_score = 2 * (precision * sensitivity) / (precision + sensitivity) if (precision + sensitivity) > 0 else 0

print("Metrics (with 'Female' as positive class):")
print(f"  Sensitivity (Recall/TPR):        {sensitivity:.4f} ({sensitivity*100:.2f}%)")
print(f"  Specificity (TNR):               {specificity:.4f} ({specificity*100:.2f}%)")
print(f"  Precision (PPV):                 {precision:.4f} ({precision*100:.2f}%)")
print(f"  F1-Score:                        {f1_score:.4f}")
print()

print("Confusion Matrix Components:")
print(f"  True Positives (TP):   {TP}")
print(f"  True Negatives (TN):   {TN}")
print(f"  False Positives (FP):  {FP}")
print(f"  False Negatives (FN):  {FN}")
print()

# ============================================================================
# QUESTION 6: What is the prevalence (% of females)?
# ============================================================================

print("="*80)
print("QUESTION 6: Prevalence (% of Females)")
print("="*80)
print()

# Calculate prevalence
n_female = (dat['sex'] == 'Female').sum()
n_total = len(dat)
prevalence = n_female / n_total

print(f"Number of Females:     {n_female}")
print(f"Total observations:    {n_total}")
print(f"Prevalence (% Female): {prevalence:.4f} ({prevalence*100:.2f}%)")
print()

# ============================================================================
# VISUALIZATION
# ============================================================================

print("="*80)
print("CREATING VISUALIZATIONS...")
print("="*80)
print()

# Create figure with subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Bar plot: Sex distribution by Type
ax1 = axes[0, 0]
type_sex_counts = pd.crosstab(dat['type'], dat['sex'])
type_sex_counts.plot(kind='bar', ax=ax1, color=['#F8766D', '#00BFC4'])
ax1.set_title('Sex Distribution by Type', fontsize=14, fontweight='bold')
ax1.set_xlabel('Type', fontsize=12)
ax1.set_ylabel('Count', fontsize=12)
ax1.legend(title='Sex')
ax1.set_xticklabels(ax1.get_xticklabels(), rotation=0)

# 2. Confusion Matrix Heatmap
ax2 = axes[0, 1]
sns.heatmap(cm_df, annot=True, fmt='d', cmap='Blues', ax=ax2, cbar_kws={'label': 'Count'})
ax2.set_title('Confusion Matrix', fontsize=14, fontweight='bold')
ax2.set_ylabel('Actual', fontsize=12)
ax2.set_xlabel('Predicted', fontsize=12)

# 3. Proportion plot
ax3 = axes[1, 0]
proportions_plot = pd.crosstab(dat['type'], dat['sex'], normalize='index')
proportions_plot.plot(kind='bar', stacked=True, ax=ax3, color=['#F8766D', '#00BFC4'])
ax3.set_title('Sex Proportion by Type (Normalized)', fontsize=14, fontweight='bold')
ax3.set_xlabel('Type', fontsize=12)
ax3.set_ylabel('Proportion', fontsize=12)
ax3.legend(title='Sex')
ax3.set_xticklabels(ax3.get_xticklabels(), rotation=0)
ax3.set_ylim([0, 1])

# 4. Metrics comparison
ax4 = axes[1, 1]
metrics_data = pd.DataFrame({
    'Metric': ['Accuracy', 'Sensitivity', 'Specificity', 'Precision', 'F1-Score'],
    'Value': [accuracy, sensitivity, specificity, precision, f1_score]
})
bars = ax4.barh(metrics_data['Metric'], metrics_data['Value'], color='#00BFC4')
ax4.set_xlim([0, 1])
ax4.set_xlabel('Score', fontsize=12)
ax4.set_title('Performance Metrics', fontsize=14, fontweight='bold')
ax4.grid(axis='x', alpha=0.3)

# Add value labels on bars
for i, bar in enumerate(bars):
    width = bar.get_width()
    ax4.text(width + 0.02, bar.get_y() + bar.get_height()/2, 
             f'{metrics_data["Value"].iloc[i]:.3f}',
             ha='left', va='center', fontsize=10)

plt.tight_layout()

# Save in the same directory as the script
import os
output_dir = 'outputs'
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, 'exercise_27_5_visualizations.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"✓ Visualizations saved: {output_path}")
print()

# ============================================================================
# SUMMARY
# ============================================================================

print("="*80)
print("SUMMARY - EXERCISE 27.5")
print("="*80)
print()

print("📊 KEY FINDINGS:")
print(f"  1. The 'type' variable IS predictive of sex (p-value = {p_value:.4f})")
print(f"  2. Prediction accuracy: {accuracy*100:.2f}%")
print(f"  3. Sensitivity (correctly predicting females): {sensitivity*100:.2f}%")
print(f"  4. Specificity (correctly predicting males): {specificity*100:.2f}%")
print(f"  5. Prevalence of females in dataset: {prevalence*100:.2f}%")
print()

print("🎯 INTERPRETATION:")
print("  - In-class students are predominantly male")
print("  - Online students have more balanced gender distribution")
print("  - The 'type' variable can be used as a simple predictor for sex")
print("  - However, accuracy is not perfect due to within-group variability")
print()

print("="*80)
print("EXERCISE 27.5 COMPLETED!")
print("="*80)
