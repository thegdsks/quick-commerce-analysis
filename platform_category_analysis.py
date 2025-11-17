import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Read data
df = pd.read_excel('responses.xlsx')

print("="*100)
print("PLATFORM PREFERENCES BY CATEGORY ANALYSIS")
print("="*100)

# Define column mapping for easier access
tier_col = 'Which city category do you live in?'
category_cols = {
    'Groceries': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Groceries/Fresh Produce]',
    'Packaged Food': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Packaged Food/Beverages]',
    'Personal Care': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Personal Care/Cosmetics]',
    'Home/Kitchen': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Home/Kitchen Essentials]',
    'Electronics': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Electronics/Accessories]',
    'Medicines': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Medicines/Healthcare]'
}

# Function to parse multi-select responses
def parse_platforms(response):
    """Parse comma-separated platform responses"""
    if pd.isna(response):
        return []
    platforms = [p.strip() for p in str(response).split(',')]
    return platforms

# Function to count platform mentions
def count_platform_mentions(series):
    """Count how many times each platform is mentioned"""
    all_platforms = []
    for response in series:
        all_platforms.extend(parse_platforms(response))

    counter = Counter(all_platforms)
    return dict(counter)

print("\n" + "="*100)
print("1. OVERALL PLATFORM PREFERENCES BY CATEGORY")
print("="*100)

overall_results = {}
for category_name, col_name in category_cols.items():
    print(f"\n{category_name}:")
    print("-" * 60)

    platform_counts = count_platform_mentions(df[col_name])

    # Sort by count
    sorted_platforms = sorted(platform_counts.items(), key=lambda x: x[1], reverse=True)

    total_responses = df[col_name].notna().sum()

    for platform, count in sorted_platforms:
        if platform != 'None':  # Filter out 'None' responses
            percentage = (count / total_responses) * 100
            print(f"  {platform}: {count} mentions ({percentage:.1f}%)")

    overall_results[category_name] = platform_counts

print("\n" + "="*100)
print("2. PLATFORM PREFERENCES BY CATEGORY - TIER-WISE BREAKDOWN")
print("="*100)

tier_results = {}

for category_name, col_name in category_cols.items():
    print(f"\n{'='*60}")
    print(f"CATEGORY: {category_name}")
    print('='*60)

    tier_results[category_name] = {}

    for tier in ['Tier-1', 'Tier-2', 'Tier-3']:
        tier_df = df[df[tier_col] == tier]
        platform_counts = count_platform_mentions(tier_df[col_name])

        print(f"\n  {tier}:")
        print(f"  {'-'*50}")

        # Sort by count
        sorted_platforms = sorted(platform_counts.items(), key=lambda x: x[1], reverse=True)

        total_responses = tier_df[col_name].notna().sum()

        if total_responses > 0:
            for platform, count in sorted_platforms[:5]:  # Top 5 platforms
                if platform != 'None':
                    percentage = (count / total_responses) * 100
                    print(f"    {platform}: {count} mentions ({percentage:.1f}% of {total_responses} responses)")
        else:
            print(f"    No responses for {tier}")

        tier_results[category_name][tier] = platform_counts

print("\n" + "="*100)
print("3. TIER COMPARISON SUMMARY")
print("="*100)

# Create summary comparison table
print("\nTop Platform by Category and Tier:")
print("-" * 80)
print(f"{'Category':<20} {'Tier-1':<25} {'Tier-2':<25} {'Tier-3':<25}")
print("-" * 80)

for category_name in category_cols.keys():
    row = [category_name]

    for tier in ['Tier-1', 'Tier-2', 'Tier-3']:
        platforms = tier_results[category_name].get(tier, {})
        if platforms:
            # Filter out 'None'
            filtered = {k: v for k, v in platforms.items() if k != 'None'}
            if filtered:
                top_platform = max(filtered.items(), key=lambda x: x[1])
                row.append(f"{top_platform[0][:20]} ({top_platform[1]})")
            else:
                row.append("N/A")
        else:
            row.append("N/A")

    print(f"{row[0]:<20} {row[1]:<25} {row[2]:<25} {row[3]:<25}")

print("\n" + "="*100)
print("4. TIER DISTRIBUTION")
print("="*100)
tier_counts = df[tier_col].value_counts()
print(tier_counts)
print(f"\nTotal responses: {len(df)}")

# Save detailed results to CSV
print("\n" + "="*100)
print("5. SAVING DETAILED RESULTS")
print("="*100)

# Create detailed breakdown by category and tier
detailed_data = []

for category_name, col_name in category_cols.items():
    for tier in ['Tier-1', 'Tier-2', 'Tier-3']:
        tier_df = df[df[tier_col] == tier]
        platform_counts = count_platform_mentions(tier_df[col_name])
        total_responses = tier_df[col_name].notna().sum()

        for platform, count in platform_counts.items():
            if platform != 'None':
                percentage = (count / total_responses * 100) if total_responses > 0 else 0
                detailed_data.append({
                    'Category': category_name,
                    'Tier': tier,
                    'Platform': platform,
                    'Mentions': count,
                    'Total_Responses': total_responses,
                    'Percentage': round(percentage, 2)
                })

results_df = pd.DataFrame(detailed_data)
results_df.to_csv('results/platform_category_tier_analysis.csv', index=False)
print("Detailed results saved to: results/platform_category_tier_analysis.csv")

print("\n" + "="*100)
print("ANALYSIS COMPLETE")
print("="*100)
