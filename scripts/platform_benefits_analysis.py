import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Read data
df = pd.read_excel('responses.xlsx')

print("="*100)
print("PLATFORM RATINGS BY BENEFITS/ATTRIBUTES ANALYSIS")
print("="*100)

tier_col = 'Which city category do you live in?'

# Define platforms and their rating columns
platforms = {
    'Blinkit': {
        'On-time delivery': 'Blinkit: [On-time delivery]',
        'Product quality': 'Blinkit: [Product quality]',
        'Prices & discounts': 'Blinkit: [Prices & discounts]',
        'Refund reliability': 'Blinkit: [Refund reliability]',
        'Trustworthiness': 'Blinkit: [Trustworthiness]',
        'Overall satisfaction': 'Blinkit: [Overall satisfaction]'
    },
    'Swiggy Instamart': {
        'On-time delivery': 'Swiggy Instamart:  [On-time delivery]',
        'Product quality': 'Swiggy Instamart:  [Product quality]',
        'Prices & discounts': 'Swiggy Instamart:  [Prices & discounts]',
        'Refund reliability': 'Swiggy Instamart:  [Refund reliability]',
        'Trustworthiness': 'Swiggy Instamart:  [Trustworthiness]',
        'Overall satisfaction': 'Swiggy Instamart:  [Overall satisfaction]'
    },
    'Zepto': {
        'On-time delivery': 'Zepto:  [On-time delivery]',
        'Product quality': 'Zepto:  [Product quality]',
        'Prices & discounts': 'Zepto:  [Prices & discounts]',
        'Refund reliability': 'Zepto:  [Refund reliability]',
        'Trustworthiness': 'Zepto:  [Trustworthiness]',
        'Overall satisfaction': 'Zepto:  [Overall satisfaction]'
    }
}

# Likert scale mapping
likert_mapping = {
    'Strongly Disagree': 1,
    'Disagree': 2,
    'Neutral': 3,
    'Agree': 4,
    'Strongly Agree': 5
}

# Function to calculate rating statistics
def calculate_ratings(series):
    """Calculate rating statistics for a series"""
    # Map to numeric values
    numeric_series = series.map(likert_mapping)

    stats = {
        'mean': numeric_series.mean(),
        'median': numeric_series.median(),
        'count': numeric_series.count(),
        'strongly_agree_pct': (series == 'Strongly Agree').sum() / series.notna().sum() * 100 if series.notna().sum() > 0 else 0,
        'agree_pct': (series == 'Agree').sum() / series.notna().sum() * 100 if series.notna().sum() > 0 else 0,
        'positive_pct': ((series == 'Agree') | (series == 'Strongly Agree')).sum() / series.notna().sum() * 100 if series.notna().sum() > 0 else 0
    }

    return stats

print("\n" + "="*100)
print("1. OVERALL PLATFORM RATINGS BY BENEFIT")
print("="*100)

overall_ratings = {}

for platform_name, benefits in platforms.items():
    print(f"\n{platform_name}")
    print("=" * 80)

    platform_data = {}

    for benefit_name, col_name in benefits.items():
        stats = calculate_ratings(df[col_name])
        platform_data[benefit_name] = stats

        print(f"\n  {benefit_name}:")
        print(f"    Mean Score: {stats['mean']:.2f}/5.0")
        print(f"    Responses: {stats['count']:.0f}")
        print(f"    Positive (Agree + Strongly Agree): {stats['positive_pct']:.1f}%")
        print(f"    Strongly Agree: {stats['strongly_agree_pct']:.1f}%")

    overall_ratings[platform_name] = platform_data

print("\n" + "="*100)
print("2. PLATFORM RATINGS BY TIER")
print("="*100)

tier_ratings = {}

for tier in ['Tier-1', 'Tier-2', 'Tier-3']:
    print(f"\n{'='*80}")
    print(f"TIER: {tier}")
    print('='*80)

    tier_df = df[df[tier_col] == tier]

    if len(tier_df) == 0:
        print("  No responses for this tier")
        continue

    tier_ratings[tier] = {}

    for platform_name, benefits in platforms.items():
        print(f"\n  {platform_name}:")
        print(f"  {'-'*70}")

        platform_data = {}

        for benefit_name, col_name in benefits.items():
            stats = calculate_ratings(tier_df[col_name])
            platform_data[benefit_name] = stats

            if stats['count'] >= 5:  # Only show if sufficient responses
                print(f"    {benefit_name:<25} Mean: {stats['mean']:.2f} | Positive: {stats['positive_pct']:.1f}% | n={stats['count']:.0f}")

        tier_ratings[tier][platform_name] = platform_data

print("\n" + "="*100)
print("3. COMPARISON: BEST RATED ATTRIBUTES BY PLATFORM")
print("="*100)

print("\nOverall (All Tiers):")
print("-" * 80)
print(f"{'Platform':<20} {'Best Rated Attribute':<30} {'Mean Score':<15} {'Positive %'}")
print("-" * 80)

for platform_name, benefits_data in overall_ratings.items():
    # Find best rated attribute
    best_benefit = max(benefits_data.items(), key=lambda x: x[1]['mean'])
    print(f"{platform_name:<20} {best_benefit[0]:<30} {best_benefit[1]['mean']:.2f}/5.0         {best_benefit[1]['positive_pct']:.1f}%")

print("\n" + "="*100)
print("4. COMPARISON: WEAKEST RATED ATTRIBUTES BY PLATFORM")
print("="*100)

print("\nOverall (All Tiers):")
print("-" * 80)
print(f"{'Platform':<20} {'Weakest Rated Attribute':<30} {'Mean Score':<15} {'Positive %'}")
print("-" * 80)

for platform_name, benefits_data in overall_ratings.items():
    # Find weakest rated attribute
    weakest_benefit = min(benefits_data.items(), key=lambda x: x[1]['mean'])
    print(f"{platform_name:<20} {weakest_benefit[0]:<30} {weakest_benefit[1]['mean']:.2f}/5.0         {weakest_benefit[1]['positive_pct']:.1f}%")

print("\n" + "="*100)
print("5. TIER COMPARISON: RATING DIFFERENCES")
print("="*100)

# Compare Tier-1 vs Tier-2
if 'Tier-1' in tier_ratings and 'Tier-2' in tier_ratings:
    print("\nTier-1 vs Tier-2 Comparison:")
    print("=" * 100)

    for platform_name in platforms.keys():
        print(f"\n{platform_name}:")
        print("-" * 80)
        print(f"{'Benefit':<25} {'Tier-1 Mean':<15} {'Tier-2 Mean':<15} {'Difference'}")
        print("-" * 80)

        for benefit_name in platforms[platform_name].keys():
            tier1_mean = tier_ratings['Tier-1'][platform_name][benefit_name]['mean']
            tier2_mean = tier_ratings['Tier-2'][platform_name][benefit_name]['mean']

            # Only show if both tiers have sufficient responses
            tier1_count = tier_ratings['Tier-1'][platform_name][benefit_name]['count']
            tier2_count = tier_ratings['Tier-2'][platform_name][benefit_name]['count']

            if tier1_count >= 5 and tier2_count >= 3:
                diff = tier1_mean - tier2_mean
                print(f"{benefit_name:<25} {tier1_mean:.2f}            {tier2_mean:.2f}            {diff:+.2f}")

print("\n" + "="*100)
print("6. SAVING DETAILED RESULTS")
print("="*100)

# Create detailed breakdown
detailed_data = []

for tier in ['Tier-1', 'Tier-2', 'Tier-3']:
    tier_df = df[df[tier_col] == tier]

    if len(tier_df) == 0:
        continue

    for platform_name, benefits in platforms.items():
        for benefit_name, col_name in benefits.items():
            stats = calculate_ratings(tier_df[col_name])

            detailed_data.append({
                'Tier': tier,
                'Platform': platform_name,
                'Benefit': benefit_name,
                'Mean_Score': round(stats['mean'], 2),
                'Median_Score': stats['median'],
                'Response_Count': stats['count'],
                'Positive_Pct': round(stats['positive_pct'], 2),
                'Strongly_Agree_Pct': round(stats['strongly_agree_pct'], 2),
                'Agree_Pct': round(stats['agree_pct'], 2)
            })

results_df = pd.DataFrame(detailed_data)
results_df.to_csv('results/platform_benefits_tier_analysis.csv', index=False)
print("Detailed results saved to: results/platform_benefits_tier_analysis.csv")

# Also create overall (non-tier) analysis
overall_data = []

for platform_name, benefits in platforms.items():
    for benefit_name, col_name in benefits.items():
        stats = calculate_ratings(df[col_name])

        overall_data.append({
            'Platform': platform_name,
            'Benefit': benefit_name,
            'Mean_Score': round(stats['mean'], 2),
            'Median_Score': stats['median'],
            'Response_Count': stats['count'],
            'Positive_Pct': round(stats['positive_pct'], 2),
            'Strongly_Agree_Pct': round(stats['strongly_agree_pct'], 2),
            'Agree_Pct': round(stats['agree_pct'], 2)
        })

overall_results_df = pd.DataFrame(overall_data)
overall_results_df.to_csv('results/platform_benefits_overall_analysis.csv', index=False)
print("Overall results saved to: results/platform_benefits_overall_analysis.csv")

print("\n" + "="*100)
print("ANALYSIS COMPLETE")
print("="*100)
