import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
import matplotlib.pyplot as plt
import seaborn as sns

# Read data
df = pd.read_excel('responses.xlsx')

print("="*100)
print("USAGE BEHAVIOR AND STATISTICAL ANALYSIS")
print("="*100)

# Column names
tier_col = 'Which city category do you live in?'
usage_freq_col = 'How frequently do you use quick commerce services?'
aov_col = 'Average order value per transaction (₹)'
main_reason_col = 'Main reason for using quick commerce'
top_category_col = 'What category of products do you order most frequently via quick commerce?'

print("\n" + "="*100)
print("1. USAGE FREQUENCY ANALYSIS")
print("="*100)

# Usage frequency overall
usage_freq = df[usage_freq_col].value_counts().sort_values(ascending=False)
usage_freq_pct = (usage_freq / usage_freq.sum() * 100).round(1)

print("\nOverall Usage Frequency:")
print("-" * 60)
for freq, count in usage_freq.items():
    pct = usage_freq_pct[freq]
    print(f"  {freq:<30} {count:>4} ({pct:>5.1f}%)")

# Usage frequency by tier
print("\n\nUsage Frequency by City Tier:")
print("-" * 60)
usage_by_tier = pd.crosstab(df[tier_col], df[usage_freq_col], margins=True)
print(usage_by_tier)

print("\n" + "="*100)
print("2. AVERAGE ORDER VALUE (AOV) ANALYSIS")
print("="*100)

# AOV overall
aov = df[aov_col].value_counts().sort_values(ascending=False)
aov_pct = (aov / aov.sum() * 100).round(1)

print("\nOverall Average Order Value Distribution:")
print("-" * 60)
for value, count in aov.items():
    if pd.notna(value):
        pct = aov_pct[value]
        print(f"  {value:<30} {count:>4} ({pct:>5.1f}%)")

# AOV by tier
print("\n\nAOV by City Tier:")
print("-" * 60)
aov_by_tier = pd.crosstab(df[tier_col], df[aov_col], margins=True)
print(aov_by_tier)

print("\n" + "="*100)
print("3. MAIN REASON FOR USING QUICK COMMERCE")
print("="*100)

# Main reason overall
main_reason = df[main_reason_col].value_counts().sort_values(ascending=False)
main_reason_pct = (main_reason / main_reason.sum() * 100).round(1)

print("\nMain Reasons (Overall):")
print("-" * 60)
for reason, count in main_reason.items():
    if pd.notna(reason):
        pct = main_reason_pct[reason]
        print(f"  {reason:<30} {count:>4} ({pct:>5.1f}%)")

# Main reason by tier
print("\n\nMain Reason by City Tier:")
print("-" * 60)
reason_by_tier = pd.crosstab(df[tier_col], df[main_reason_col], margins=True)
print(reason_by_tier)

print("\n" + "="*100)
print("4. TOP PRODUCT CATEGORIES ORDERED")
print("="*100)

# Parse multi-select responses
def parse_categories(response):
    if pd.isna(response):
        return []
    return [c.strip() for c in str(response).split(',')]

# Count all category mentions
from collections import Counter
all_categories = []
for response in df[top_category_col].dropna():
    all_categories.extend(parse_categories(response))

category_counts = Counter(all_categories)
sorted_categories = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)

print("\nTop Product Categories Ordered (multi-select):")
print("-" * 60)
total_responses = df[top_category_col].notna().sum()
for category, count in sorted_categories[:10]:  # Top 10
    pct = (count / total_responses * 100)
    print(f"  {category:<40} {count:>4} ({pct:>5.1f}%)")

print("\n" + "="*100)
print("5. CHI-SQUARE TESTS - STATISTICAL SIGNIFICANCE")
print("="*100)

# Test 1: Platform preference vs City Tier
print("\nTest 1: Do platform preferences differ significantly by city tier?")
print("-" * 80)

# Create contingency table for platform preferences by tier
# Using overall platform preference column
best_platform_col = 'Which platform do you personally find best overall (value + speed + trust)?'

# Clean up platform names
df_clean = df.copy()
df_clean[best_platform_col] = df_clean[best_platform_col].replace({
    'Flipkart in minutes': 'Flipkart Minutes',
    'Big Basket': 'BigBasket Now'
})

# Filter out Tier-3 (only 1 response)
df_tier12 = df_clean[df_clean[tier_col].isin(['Tier-1', 'Tier-2'])]

contingency_platform = pd.crosstab(
    df_tier12[tier_col],
    df_tier12[best_platform_col]
)

print("\nContingency Table (Tier vs Best Platform):")
print(contingency_platform)

if contingency_platform.size > 0:
    chi2, p_value, dof, expected = chi2_contingency(contingency_platform)
    print(f"\nChi-square statistic: {chi2:.4f}")
    print(f"P-value: {p_value:.4f}")
    print(f"Degrees of freedom: {dof}")

    if p_value < 0.05:
        print(f"✓ Result: SIGNIFICANT (p < 0.05) - Platform preference DOES differ by tier")
    else:
        print(f"✗ Result: NOT SIGNIFICANT (p >= 0.05) - No significant difference by tier")

# Test 2: Usage frequency vs City Tier
print("\n\nTest 2: Does usage frequency differ significantly by city tier?")
print("-" * 80)

contingency_usage = pd.crosstab(
    df_tier12[tier_col],
    df_tier12[usage_freq_col]
)

print("\nContingency Table (Tier vs Usage Frequency):")
print(contingency_usage)

if contingency_usage.size > 0:
    chi2, p_value, dof, expected = chi2_contingency(contingency_usage)
    print(f"\nChi-square statistic: {chi2:.4f}")
    print(f"P-value: {p_value:.4f}")
    print(f"Degrees of freedom: {dof}")

    if p_value < 0.05:
        print(f"✓ Result: SIGNIFICANT (p < 0.05) - Usage frequency DOES differ by tier")
    else:
        print(f"✗ Result: NOT SIGNIFICANT (p >= 0.05) - No significant difference by tier")

# Test 3: AOV vs City Tier
print("\n\nTest 3: Does average order value differ significantly by city tier?")
print("-" * 80)

contingency_aov = pd.crosstab(
    df_tier12[tier_col],
    df_tier12[aov_col]
)

print("\nContingency Table (Tier vs AOV):")
print(contingency_aov)

if contingency_aov.size > 0:
    chi2, p_value, dof, expected = chi2_contingency(contingency_aov)
    print(f"\nChi-square statistic: {chi2:.4f}")
    print(f"P-value: {p_value:.4f}")
    print(f"Degrees of freedom: {dof}")

    if p_value < 0.05:
        print(f"✓ Result: SIGNIFICANT (p < 0.05) - AOV DOES differ by tier")
    else:
        print(f"✗ Result: NOT SIGNIFICANT (p >= 0.05) - No significant difference by tier")

print("\n" + "="*100)
print("6. SAVING RESULTS")
print("="*100)

# Create summary dataframe for usage behavior
usage_summary = pd.DataFrame({
    'Metric': ['Usage Frequency', 'AOV', 'Main Reason'],
    'Most_Common_Overall': [
        usage_freq.index[0],
        aov.index[0] if len(aov) > 0 else 'N/A',
        main_reason.index[0]
    ],
    'Most_Common_Percentage': [
        usage_freq_pct.iloc[0],
        aov_pct.iloc[0] if len(aov_pct) > 0 else 0,
        main_reason_pct.iloc[0]
    ]
})

usage_summary.to_csv('results/usage_behavior_summary.csv', index=False)
print("Usage behavior summary saved to: results/usage_behavior_summary.csv")

# Save chi-square test results
chi_square_results = pd.DataFrame({
    'Test': [
        'Platform preference vs Tier',
        'Usage frequency vs Tier',
        'AOV vs Tier'
    ],
    'Status': ['Completed', 'Completed', 'Completed']
})

chi_square_results.to_csv('results/statistical_tests.csv', index=False)
print("Statistical test results saved to: results/statistical_tests.csv")

print("\n" + "="*100)
print("ANALYSIS COMPLETE")
print("="*100)
