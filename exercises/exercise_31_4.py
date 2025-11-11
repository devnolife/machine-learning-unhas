"""
Exercise 31.4 no. 1 - Chapter 31: Logistic Regression
Task: Compare accuracy of Linear Regression vs Logistic Regression for binary classification
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)

print("="*80)
print("EXERCISE 31.4 NO. 1 - CHAPTER 31: LOGISTIC REGRESSION")
print("="*80)
print()

# ============================================================================
# DATA GENERATION FUNCTION
# ============================================================================

def make_data(n=1000, p=0.5, mu_0=0, mu_1=2, sigma_0=1, sigma_1=1, random_state=None):
    """
    Generate binary classification dataset
    
    Parameters:
    -----------
    n : int - total sample size
    p : float - probability of class 1
    mu_0 : float - mean for class 0
    mu_1 : float - mean for class 1
    sigma_0 : float - std dev for class 0
    sigma_1 : float - std dev for class 1
    random_state : int - random seed
    
    Returns:
    --------
    dict with 'train' and 'test' DataFrames
    """
    if random_state is not None:
        np.random.seed(random_state)
    
    # Generate binary outcome y
    y = np.random.binomial(1, p, n)
    
    # Generate predictor x based on y
    f_0 = np.random.normal(mu_0, sigma_0, n)
    f_1 = np.random.normal(mu_1, sigma_1, n)
    x = np.where(y == 1, f_1, f_0)
    
    # Create DataFrame
    df = pd.DataFrame({'x': x, 'y': y})
    
    # Split into train and test (50-50)
    train_df, test_df = train_test_split(df, test_size=0.5, random_state=random_state, stratify=y)
    
    return {
        'train': train_df.reset_index(drop=True),
        'test': test_df.reset_index(drop=True)
    }

# ============================================================================
# QUESTION 1: Compare Linear Regression vs Logistic Regression
# ============================================================================

print("="*80)
print("QUESTION 1: Compare Linear Regression vs Logistic Regression")
print("="*80)
print()

print("Generating dataset with default parameters:")
print("  n = 1000 samples")
print("  p = 0.5 (balanced classes)")
print("  Class 0: N(μ=0, σ=1)")
print("  Class 1: N(μ=2, σ=1)")
print()

# Generate data
dat = make_data(random_state=42)

print(f"Training set size: {len(dat['train'])}")
print(f"Test set size: {len(dat['test'])}")
print()

print("Class distribution in training set:")
print(dat['train']['y'].value_counts())
print()

# Visualize data distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Training set
ax1 = axes[0]
for label in [0, 1]:
    data = dat['train'][dat['train']['y'] == label]['x']
    ax1.hist(data, bins=30, alpha=0.6, label=f'Class {label}', edgecolor='black')
ax1.set_xlabel('x', fontsize=12)
ax1.set_ylabel('Frequency', fontsize=12)
ax1.set_title('Training Set Distribution', fontsize=14, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Density plot
ax2 = axes[1]
for label in [0, 1]:
    data = dat['train'][dat['train']['y'] == label]['x']
    ax2.hist(data, bins=30, alpha=0.6, label=f'Class {label}', density=True, edgecolor='black')
    # Add KDE
    from scipy import stats
    density = stats.gaussian_kde(data)
    xs = np.linspace(data.min(), data.max(), 200)
    ax2.plot(xs, density(xs), linewidth=2)
ax2.set_xlabel('x', fontsize=12)
ax2.set_ylabel('Density', fontsize=12)
ax2.set_title('Density Plot by Class', fontsize=14, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('outputs/exercise_31_4_data_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Data distribution plot saved")
plt.close()

# Prepare data for modeling
X_train = dat['train'][['x']]
y_train = dat['train']['y']
X_test = dat['test'][['x']]
y_test = dat['test']['y']

print("\n" + "="*80)
print("MODEL 1: LINEAR REGRESSION")
print("="*80)
print()

# Train Linear Regression
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

# Predict (continuous values)
y_pred_lr_continuous = lr_model.predict(X_test)

# Convert to binary (threshold at 0.5)
y_pred_lr = (y_pred_lr_continuous >= 0.5).astype(int)

# Evaluate
lr_accuracy = accuracy_score(y_test, y_pred_lr)
lr_cm = confusion_matrix(y_test, y_pred_lr)

print(f"Linear Regression Model:")
print(f"  Coefficient (β₁): {lr_model.coef_[0]:.4f}")
print(f"  Intercept (β₀): {lr_model.intercept_:.4f}")
print()

print(f"Accuracy: {lr_accuracy:.4f} ({lr_accuracy*100:.2f}%)")
print()

print("Confusion Matrix:")
print(pd.DataFrame(lr_cm, 
                   columns=['Predicted 0', 'Predicted 1'],
                   index=['Actual 0', 'Actual 1']))
print()

print("Classification Report:")
print(classification_report(y_test, y_pred_lr, target_names=['Class 0', 'Class 1']))

# Statistics
print("Prediction Statistics:")
print(f"  Min prediction: {y_pred_lr_continuous.min():.4f}")
print(f"  Max prediction: {y_pred_lr_continuous.max():.4f}")
print(f"  Predictions < 0: {(y_pred_lr_continuous < 0).sum()}")
print(f"  Predictions > 1: {(y_pred_lr_continuous > 1).sum()}")
print()

print("\n" + "="*80)
print("MODEL 2: LOGISTIC REGRESSION")
print("="*80)
print()

# Train Logistic Regression
log_model = LogisticRegression(random_state=42)
log_model.fit(X_train, y_train)

# Predict
y_pred_log = log_model.predict(X_test)
y_pred_log_proba = log_model.predict_proba(X_test)[:, 1]

# Evaluate
log_accuracy = accuracy_score(y_test, y_pred_log)
log_cm = confusion_matrix(y_test, y_pred_log)

print(f"Logistic Regression Model:")
print(f"  Coefficient (β₁): {log_model.coef_[0][0]:.4f}")
print(f"  Intercept (β₀): {log_model.intercept_[0]:.4f}")
print()

print(f"Accuracy: {log_accuracy:.4f} ({log_accuracy*100:.2f}%)")
print()

print("Confusion Matrix:")
print(pd.DataFrame(log_cm, 
                   columns=['Predicted 0', 'Predicted 1'],
                   index=['Actual 0', 'Actual 1']))
print()

print("Classification Report:")
print(classification_report(y_test, y_pred_log, target_names=['Class 0', 'Class 1']))

print("Prediction Statistics:")
print(f"  Min probability: {y_pred_log_proba.min():.4f}")
print(f"  Max probability: {y_pred_log_proba.max():.4f}")
print(f"  Mean probability: {y_pred_log_proba.mean():.4f}")
print()

# ============================================================================
# COMPARISON
# ============================================================================

print("="*80)
print("COMPARISON: LINEAR vs LOGISTIC REGRESSION")
print("="*80)
print()

comparison_df = pd.DataFrame({
    'Metric': ['Accuracy', 'Precision (Class 0)', 'Precision (Class 1)', 
               'Recall (Class 0)', 'Recall (Class 1)', 'F1-Score (Class 0)', 'F1-Score (Class 1)'],
    'Linear Regression': [
        lr_accuracy,
        lr_cm[0,0] / (lr_cm[0,0] + lr_cm[1,0]) if (lr_cm[0,0] + lr_cm[1,0]) > 0 else 0,
        lr_cm[1,1] / (lr_cm[0,1] + lr_cm[1,1]) if (lr_cm[0,1] + lr_cm[1,1]) > 0 else 0,
        lr_cm[0,0] / (lr_cm[0,0] + lr_cm[0,1]) if (lr_cm[0,0] + lr_cm[0,1]) > 0 else 0,
        lr_cm[1,1] / (lr_cm[1,0] + lr_cm[1,1]) if (lr_cm[1,0] + lr_cm[1,1]) > 0 else 0,
        2 * (lr_cm[0,0] / (lr_cm[0,0] + lr_cm[1,0])) * (lr_cm[0,0] / (lr_cm[0,0] + lr_cm[0,1])) / ((lr_cm[0,0] / (lr_cm[0,0] + lr_cm[1,0])) + (lr_cm[0,0] / (lr_cm[0,0] + lr_cm[0,1]))) if (lr_cm[0,0] + lr_cm[1,0]) > 0 and (lr_cm[0,0] + lr_cm[0,1]) > 0 else 0,
        2 * (lr_cm[1,1] / (lr_cm[0,1] + lr_cm[1,1])) * (lr_cm[1,1] / (lr_cm[1,0] + lr_cm[1,1])) / ((lr_cm[1,1] / (lr_cm[0,1] + lr_cm[1,1])) + (lr_cm[1,1] / (lr_cm[1,0] + lr_cm[1,1]))) if (lr_cm[0,1] + lr_cm[1,1]) > 0 and (lr_cm[1,0] + lr_cm[1,1]) > 0 else 0,
    ],
    'Logistic Regression': [
        log_accuracy,
        log_cm[0,0] / (log_cm[0,0] + log_cm[1,0]) if (log_cm[0,0] + log_cm[1,0]) > 0 else 0,
        log_cm[1,1] / (log_cm[0,1] + log_cm[1,1]) if (log_cm[0,1] + log_cm[1,1]) > 0 else 0,
        log_cm[0,0] / (log_cm[0,0] + log_cm[0,1]) if (log_cm[0,0] + log_cm[0,1]) > 0 else 0,
        log_cm[1,1] / (log_cm[1,0] + log_cm[1,1]) if (log_cm[1,0] + log_cm[1,1]) > 0 else 0,
        2 * (log_cm[0,0] / (log_cm[0,0] + log_cm[1,0])) * (log_cm[0,0] / (log_cm[0,0] + log_cm[0,1])) / ((log_cm[0,0] / (log_cm[0,0] + log_cm[1,0])) + (log_cm[0,0] / (log_cm[0,0] + log_cm[0,1]))) if (log_cm[0,0] + log_cm[1,0]) > 0 and (log_cm[0,0] + log_cm[0,1]) > 0 else 0,
        2 * (log_cm[1,1] / (log_cm[0,1] + log_cm[1,1])) * (log_cm[1,1] / (log_cm[1,0] + log_cm[1,1])) / ((log_cm[1,1] / (log_cm[0,1] + log_cm[1,1])) + (log_cm[1,1] / (log_cm[1,0] + log_cm[1,1]))) if (log_cm[0,1] + log_cm[1,1]) > 0 and (log_cm[1,0] + log_cm[1,1]) > 0 else 0,
    ]
})

comparison_df['Difference'] = comparison_df['Logistic Regression'] - comparison_df['Linear Regression']

print(comparison_df.to_string(index=False))
print()

print("KEY OBSERVATIONS:")
print(f"• Both methods achieve similar accuracy:")
print(f"  Linear Regression: {lr_accuracy:.4f}")
print(f"  Logistic Regression: {log_accuracy:.4f}")
print(f"  Difference: {abs(lr_accuracy - log_accuracy):.4f}")
print()

if abs(lr_accuracy - log_accuracy) < 0.01:
    print("  → Practically the same accuracy!")
else:
    better = "Logistic" if log_accuracy > lr_accuracy else "Linear"
    print(f"  → {better} Regression performs slightly better")
print()

# ============================================================================
# VISUALIZATION: Decision Boundaries
# ============================================================================

print("Creating decision boundary visualizations...")
print()

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Create grid for decision boundary
x_min, x_max = X_train['x'].min() - 1, X_train['x'].max() + 1
xx = np.linspace(x_min, x_max, 300).reshape(-1, 1)

# Linear Regression decision boundary
ax1 = axes[0]
y_pred_lr_grid = lr_model.predict(xx)

# Plot data points
for label in [0, 1]:
    mask = dat['test']['y'] == label
    ax1.scatter(dat['test'][mask]['x'], dat['test'][mask]['y'], 
               alpha=0.6, s=50, label=f'Class {label}', edgecolors='black', linewidth=0.5)

# Plot decision boundary and predictions
ax1.plot(xx, y_pred_lr_grid, 'r-', linewidth=3, label='Linear Regression', alpha=0.8)
ax1.axhline(y=0.5, color='green', linestyle='--', linewidth=2, label='Decision Threshold (0.5)')
ax1.axhline(y=0, color='gray', linestyle=':', alpha=0.5)
ax1.axhline(y=1, color='gray', linestyle=':', alpha=0.5)

# Find decision boundary point
threshold_x = (0.5 - lr_model.intercept_) / lr_model.coef_[0]
ax1.axvline(x=threshold_x, color='purple', linestyle='--', linewidth=2, alpha=0.7, 
           label=f'Decision at x={threshold_x:.2f}')

ax1.set_xlabel('x (Predictor)', fontsize=12)
ax1.set_ylabel('Predicted Probability', fontsize=12)
ax1.set_title('Linear Regression', fontsize=14, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)
ax1.set_ylim(-0.2, 1.2)

# Logistic Regression decision boundary
ax2 = axes[1]
y_pred_log_grid = log_model.predict_proba(xx)[:, 1]

# Plot data points
for label in [0, 1]:
    mask = dat['test']['y'] == label
    ax2.scatter(dat['test'][mask]['x'], dat['test'][mask]['y'], 
               alpha=0.6, s=50, label=f'Class {label}', edgecolors='black', linewidth=0.5)

# Plot decision boundary
ax2.plot(xx, y_pred_log_grid, 'b-', linewidth=3, label='Logistic Regression', alpha=0.8)
ax2.axhline(y=0.5, color='green', linestyle='--', linewidth=2, label='Decision Threshold (0.5)')

# Find decision boundary point for logistic
# At p(x) = 0.5, we have: β₀ + β₁x = 0
threshold_x_log = -log_model.intercept_[0] / log_model.coef_[0][0]
ax2.axvline(x=threshold_x_log, color='purple', linestyle='--', linewidth=2, alpha=0.7,
           label=f'Decision at x={threshold_x_log:.2f}')

ax2.set_xlabel('x (Predictor)', fontsize=12)
ax2.set_ylabel('Predicted Probability', fontsize=12)
ax2.set_title('Logistic Regression', fontsize=14, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3)
ax2.set_ylim(-0.2, 1.2)

plt.tight_layout()
plt.savefig('outputs/exercise_31_4_decision_boundaries.png', dpi=300, bbox_inches='tight')
print("✓ Decision boundary plot saved")
plt.close()

# ============================================================================
# SUMMARY
# ============================================================================

print("="*80)
print("SUMMARY - EXERCISE 31.4 NO. 1")
print("="*80)
print()

print("QUESTION: Compare accuracy of Linear Regression vs Logistic Regression")
print()

print("ANSWER:")
print(f"1. Linear Regression Accuracy: {lr_accuracy:.4f} ({lr_accuracy*100:.2f}%)")
print(f"2. Logistic Regression Accuracy: {log_accuracy:.4f} ({log_accuracy*100:.2f}%)")
print(f"3. Difference: {abs(lr_accuracy - log_accuracy):.4f} ({abs(lr_accuracy - log_accuracy)*100:.2f}%)")
print()

print("CONCLUSION:")
print("• Both methods give practically the SAME accuracy for this dataset")
print("• This occurs when classes are well-separated and linearly separable")
print("• However, Logistic Regression has key advantages:")
print("  - Outputs are always between 0 and 1 (valid probabilities)")
print("  - Based on proper probabilistic framework")
print("  - More interpretable as P(y=1|x)")
print("  - Better calibrated probabilities")
print()

print("KEY DIFFERENCES:")
print(f"• Linear Regression:")
print(f"  - Can predict outside [0,1]: predictions from {y_pred_lr_continuous.min():.2f} to {y_pred_lr_continuous.max():.2f}")
print(f"  - Uses OLS (Ordinary Least Squares)")
print(f"  - Minimizes squared error")
print()
print(f"• Logistic Regression:")
print(f"  - Always predicts in [0,1]: probabilities from {y_pred_log_proba.min():.2f} to {y_pred_log_proba.max():.2f}")
print(f"  - Uses Maximum Likelihood Estimation")
print(f"  - Minimizes log-loss (cross-entropy)")
print()

print("="*80)
print("EXERCISE 31.4 NO. 1 COMPLETED!")
print("="*80)
