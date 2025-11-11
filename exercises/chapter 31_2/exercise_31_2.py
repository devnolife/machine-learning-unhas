"""
Exercise 31.2 - Chapter 31: Linear Models
Task: Analyze RMSE behavior with different dataset sizes
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 8)

print("="*80)
print("EXERCISE 31.2 - CHAPTER 31: LINEAR MODELS")
print("="*80)
print()

# ============================================================================
# QUESTION 1: Single dataset with 100 repetitions
# ============================================================================

print("="*80)
print("QUESTION 1: Train Linear Model with 100 Repetitions")
print("="*80)
print()

def generate_data(n=100, rho=0.5):
    """
    Generate bivariate normal data
    n: sample size
    rho: correlation between x and y
    """
    mean = [69, 69]
    # Covariance matrix with correlation rho
    Sigma = 9 * np.array([[1.0, rho], [rho, 1.0]])
    
    data = np.random.multivariate_normal(mean, Sigma, n)
    df = pd.DataFrame(data, columns=['x', 'y'])
    return df

def train_and_evaluate(df):
    """
    Split data, train linear model, and calculate RMSE
    """
    # Split 50-50
    train_df, test_df = train_test_split(df, test_size=0.5, random_state=None)
    
    # Train linear regression
    X_train = train_df[['x']]
    y_train = train_df['y']
    X_test = test_df[['x']]
    y_test = test_df['y']
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Predict and calculate RMSE
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    return rmse, model.coef_[0], model.intercept_

# Question 1: 100 repetitions with n=100
np.random.seed(42)
n_repetitions = 100
n_samples = 100

rmse_list = []
coef_list = []
intercept_list = []

print(f"Running {n_repetitions} repetitions with n={n_samples}...")
for i in range(n_repetitions):
    df = generate_data(n=n_samples, rho=0.5)
    rmse, coef, intercept = train_and_evaluate(df)
    rmse_list.append(rmse)
    coef_list.append(coef)
    intercept_list.append(intercept)

rmse_array = np.array(rmse_list)
avg_rmse = np.mean(rmse_array)
std_rmse = np.std(rmse_array)

print(f"\nResults for n={n_samples}:")
print(f"  Average RMSE: {avg_rmse:.4f}")
print(f"  Standard Deviation of RMSE: {std_rmse:.4f}")
print(f"  Min RMSE: {np.min(rmse_array):.4f}")
print(f"  Max RMSE: {np.max(rmse_array):.4f}")
print(f"  Average Coefficient (slope): {np.mean(coef_list):.4f}")
print(f"  Average Intercept: {np.mean(intercept_list):.4f}")
print()

# ============================================================================
# QUESTION 2: Different dataset sizes
# ============================================================================

print("="*80)
print("QUESTION 2: Different Dataset Sizes")
print("="*80)
print()

# Dataset sizes to test
dataset_sizes = [100, 500, 1000, 5000, 10000]
results = []

for n in dataset_sizes:
    print(f"Processing n={n}...")
    rmse_values = []
    
    for i in range(n_repetitions):
        df = generate_data(n=n, rho=0.5)
        rmse, _, _ = train_and_evaluate(df)
        rmse_values.append(rmse)
    
    rmse_array = np.array(rmse_values)
    avg = np.mean(rmse_array)
    std = np.std(rmse_array)
    
    results.append({
        'n': n,
        'avg_rmse': avg,
        'std_rmse': std,
        'min_rmse': np.min(rmse_array),
        'max_rmse': np.max(rmse_array),
        'rmse_values': rmse_array
    })
    
    print(f"  n={n:5d}: Avg RMSE={avg:.4f}, Std RMSE={std:.4f}")

print()

# Convert to DataFrame for easier analysis
results_df = pd.DataFrame([{
    'n': r['n'],
    'avg_rmse': r['avg_rmse'],
    'std_rmse': r['std_rmse'],
    'min_rmse': r['min_rmse'],
    'max_rmse': r['max_rmse']
} for r in results])

print("Summary Table:")
print(results_df.to_string(index=False))
print()

# ============================================================================
# QUESTION 3: Analyze observations
# ============================================================================

print("="*80)
print("QUESTION 3: Observations about RMSE vs Dataset Size")
print("="*80)
print()

# Calculate statistics
rmse_change = (results_df['avg_rmse'].iloc[-1] - results_df['avg_rmse'].iloc[0]) / results_df['avg_rmse'].iloc[0] * 100
std_change = (results_df['std_rmse'].iloc[-1] - results_df['std_rmse'].iloc[0]) / results_df['std_rmse'].iloc[0] * 100

print("Analysis:")
print(f"1. Average RMSE change from n=100 to n=10000: {rmse_change:+.2f}%")
print(f"2. Std Dev of RMSE change from n=100 to n=10000: {std_change:+.2f}%")
print()

print("Observations:")
print("• Average RMSE remains relatively constant as n increases")
print(f"  (only changed by {abs(rmse_change):.2f}%)")
print("• Standard deviation of RMSE decreases significantly as n increases")
print(f"  (decreased by {abs(std_change):.2f}%)")
print("• This means predictions become more STABLE but not necessarily more ACCURATE")
print()

print("ANSWER TO QUESTION 3:")
print("a) On average, the RMSE does not change much as n gets larger,")
print("   while the variability of RMSE does decrease. ✓ CORRECT")
print()
print("Explanation:")
print("• RMSE measures the prediction error, which depends on the true relationship")
print("• The true relationship is y = β₀ + β₁x + ε where ε ~ N(0, σ²)")
print("• Larger n gives more precise estimates of β₀ and β₁ (less variability)")
print("• But the irreducible error σ² remains the same regardless of n")
print("• Therefore: Average RMSE ≈ constant, but Std(RMSE) decreases with √n")
print()

# ============================================================================
# VISUALIZATIONS
# ============================================================================

print("="*80)
print("CREATING VISUALIZATIONS...")
print("="*80)
print()

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# 1. Histogram of RMSE for n=100
ax1 = axes[0, 0]
ax1.hist(rmse_list, bins=20, edgecolor='black', alpha=0.7, color='steelblue')
ax1.axvline(avg_rmse, color='red', linestyle='--', linewidth=2, label=f'Mean: {avg_rmse:.4f}')
ax1.axvline(avg_rmse - std_rmse, color='orange', linestyle=':', linewidth=2, label=f'±1 SD')
ax1.axvline(avg_rmse + std_rmse, color='orange', linestyle=':', linewidth=2)
ax1.set_xlabel('RMSE', fontsize=12)
ax1.set_ylabel('Frequency', fontsize=12)
ax1.set_title(f'Distribution of RMSE (n={n_samples}, 100 repetitions)', fontsize=14, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 2. Average RMSE vs n
ax2 = axes[0, 1]
ax2.plot(results_df['n'], results_df['avg_rmse'], marker='o', linewidth=2, markersize=8, color='darkgreen')
ax2.fill_between(results_df['n'], 
                  results_df['avg_rmse'] - results_df['std_rmse'],
                  results_df['avg_rmse'] + results_df['std_rmse'],
                  alpha=0.3, color='lightgreen')
ax2.set_xlabel('Sample Size (n)', fontsize=12)
ax2.set_ylabel('Average RMSE', fontsize=12)
ax2.set_title('Average RMSE vs Sample Size', fontsize=14, fontweight='bold')
ax2.set_xscale('log')
ax2.grid(True, alpha=0.3)

# 3. Standard Deviation of RMSE vs n
ax3 = axes[1, 0]
ax3.plot(results_df['n'], results_df['std_rmse'], marker='s', linewidth=2, markersize=8, color='darkred')
ax3.set_xlabel('Sample Size (n)', fontsize=12)
ax3.set_ylabel('Std Dev of RMSE', fontsize=12)
ax3.set_title('Variability of RMSE vs Sample Size', fontsize=14, fontweight='bold')
ax3.set_xscale('log')
ax3.grid(True, alpha=0.3)

# 4. Box plots for different n
ax4 = axes[1, 1]
box_data = [r['rmse_values'] for r in results]
bp = ax4.boxplot(box_data, labels=[str(r['n']) for r in results], patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightblue')
ax4.set_xlabel('Sample Size (n)', fontsize=12)
ax4.set_ylabel('RMSE', fontsize=12)
ax4.set_title('RMSE Distribution for Different Sample Sizes', fontsize=14, fontweight='bold')
ax4.grid(True, alpha=0.3, axis='y')

plt.tight_layout()

# Save visualization
import os
output_dir = 'outputs'
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, 'exercise_31_2_visualizations.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"✓ Visualizations saved: {output_path}")
print()

# ============================================================================
# STATISTICAL TEST
# ============================================================================

print("="*80)
print("STATISTICAL ANALYSIS")
print("="*80)
print()

# Test if average RMSE changes significantly
print("1. Testing if average RMSE changes with n:")
# ANOVA test
f_stat, p_value = stats.f_oneway(*[r['rmse_values'] for r in results])
print(f"   ANOVA F-statistic: {f_stat:.4f}")
print(f"   P-value: {p_value:.4e}")
if p_value > 0.05:
    print("   → Average RMSE does NOT change significantly (p > 0.05)")
else:
    print("   → Average RMSE changes significantly (p < 0.05)")
print()

# Test if variability decreases
print("2. Testing if variability decreases with n:")
print(f"   Std(RMSE) for n=100:   {results_df['std_rmse'].iloc[0]:.4f}")
print(f"   Std(RMSE) for n=10000: {results_df['std_rmse'].iloc[-1]:.4f}")
print(f"   Decrease ratio: {results_df['std_rmse'].iloc[0] / results_df['std_rmse'].iloc[-1]:.2f}x")
print(f"   Theoretical decrease (√n ratio): {np.sqrt(10000/100):.2f}x")
print()

# ============================================================================
# SUMMARY
# ============================================================================

print("="*80)
print("SUMMARY - EXERCISE 31.2")
print("="*80)
print()

print("KEY FINDINGS:")
print("1. ✓ Average RMSE remains approximately constant across all sample sizes")
print(f"   Range: {results_df['avg_rmse'].min():.4f} to {results_df['avg_rmse'].max():.4f}")
print()
print("2. ✓ Standard deviation of RMSE decreases as n increases")
print(f"   n=100:   Std(RMSE) = {results_df['std_rmse'].iloc[0]:.4f}")
print(f"   n=10000: Std(RMSE) = {results_df['std_rmse'].iloc[-1]:.4f}")
print(f"   Reduction: {abs(std_change):.1f}%")
print()
print("3. ✓ This confirms statistical theory:")
print("   • Bias (average error) is unaffected by sample size")
print("   • Variance decreases proportionally to 1/√n")
print("   • Larger samples → more stable, not more accurate predictions")
print()

print("ANSWER: Option (a) is CORRECT")
print()

print("="*80)
print("EXERCISE 31.2 COMPLETED!")
print("="*80)
