import pandas as pd
import numpy as np

# Read data
df = pd.read_excel('responses.xlsx')

print("="*100)
print("DATA NORMALIZATION CHECK")
print("="*100)

print("\n" + "="*100)
print("1. PLATFORM NAME VARIATIONS")
print("="*100)

# Check all platform-related columns
platform_columns = [
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Groceries/Fresh Produce]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Packaged Food/Beverages]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Personal Care/Cosmetics]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Home/Kitchen Essentials]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Electronics/Accessories]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Medicines/Healthcare]',
    'Which platform do you personally find best overall (value + speed + trust)?'
]

print("\nUnique platform names found across all columns:")
print("-" * 80)

all_platforms = set()
for col in platform_columns:
    if col in df.columns:
        for value in df[col].dropna():
            # Split by comma for multi-select
            platforms = [p.strip() for p in str(value).split(',')]
            all_platforms.update(platforms)

# Sort and display
sorted_platforms = sorted(all_platforms)
print(f"Total unique platform names: {len(sorted_platforms)}")
print()
for platform in sorted_platforms:
    print(f"  - '{platform}'")

print("\n" + "="*100)
print("2. POTENTIAL NORMALIZATION ISSUES")
print("="*100)

# Check for variations
issues_found = []

# Case variations
case_variations = {}
for platform in all_platforms:
    lower = platform.lower()
    if lower not in case_variations:
        case_variations[lower] = []
    case_variations[lower].append(platform)

print("\nCase Variations:")
print("-" * 80)
has_case_issues = False
for lower, variations in case_variations.items():
    if len(variations) > 1:
        print(f"  ⚠️  {variations}")
        has_case_issues = True
        issues_found.append(f"Case variation: {variations}")

if not has_case_issues:
    print("  ✓ No case variations found")

# Spacing variations
print("\n\nSpacing/Whitespace Issues:")
print("-" * 80)
has_spacing_issues = False
for platform in sorted_platforms:
    if platform != platform.strip():
        print(f"  ⚠️  '{platform}' has extra whitespace")
        has_spacing_issues = True
        issues_found.append(f"Whitespace: '{platform}'")
    if '  ' in platform:
        print(f"  ⚠️  '{platform}' has double spaces")
        has_spacing_issues = True
        issues_found.append(f"Double space: '{platform}'")

if not has_spacing_issues:
    print("  ✓ No spacing issues found")

# Similar names (potential typos)
print("\n\nSimilar Platform Names (potential duplicates):")
print("-" * 80)

# Group similar names
similar_groups = {
    'Flipkart': ['Flipkart minutes', 'Flipkart Minutes', 'Flipkart in minutes'],
    'BigBasket': ['BigBasket Now', 'Big Basket', 'Bigbasket'],
    'Swiggy': ['Swiggy Instamart', 'Swiggy instamart', 'Swiggy'],
}

has_similar = False
for group_name, variations in similar_groups.items():
    found = [v for v in variations if v in all_platforms]
    if len(found) > 1:
        print(f"  ⚠️  {group_name}: {found}")
        has_similar = True
        issues_found.append(f"Similar names for {group_name}: {found}")

if not has_similar:
    print("  ✓ No similar name issues found (already standardized)")

print("\n" + "="*100)
print("3. RECOMMENDED NORMALIZATION RULES")
print("="*100)

print("\nStandardize to these canonical names:")
print("-" * 80)

normalization_map = {
    'Flipkart in minutes': 'Flipkart minutes',
    'Big Basket': 'BigBasket Now',
    'Bigbasket': 'BigBasket Now',
    'Swiggy instamart': 'Swiggy Instamart',
    'Swiggy': 'Swiggy Instamart',
}

if normalization_map:
    for old, new in normalization_map.items():
        if old in all_platforms:
            print(f"  '{old}' → '{new}'")
else:
    print("  ✓ No normalization needed")

print("\n" + "="*100)
print("4. OTHER DATA QUALITY CHECKS")
print("="*100)

# Check tier names
print("\nCity Tier Standardization:")
print("-" * 80)
tier_col = 'Which city category do you live in?'
unique_tiers = df[tier_col].unique()
print(f"Unique tier values: {unique_tiers}")

expected_tiers = ['Tier-1', 'Tier-2', 'Tier-3']
for tier in unique_tiers:
    if tier not in expected_tiers:
        print(f"  ⚠️  Unexpected tier value: '{tier}'")
        issues_found.append(f"Unexpected tier: '{tier}'")
    else:
        print(f"  ✓ '{tier}' is standardized")

# Check AOV values
print("\n\nAverage Order Value Standardization:")
print("-" * 80)
aov_col = 'Average order value per transaction (₹)'
unique_aov = df[aov_col].dropna().unique()
print(f"Unique AOV values: {unique_aov}")

expected_aov = ['<200', '200-400', '400-800', '<800']
for aov in unique_aov:
    if aov not in expected_aov:
        print(f"  ⚠️  Unexpected AOV value: '{aov}'")
        issues_found.append(f"Unexpected AOV: '{aov}'")
    else:
        print(f"  ✓ '{aov}' is standardized")

# Check usage frequency
print("\n\nUsage Frequency Standardization:")
print("-" * 80)
freq_col = 'How frequently do you use quick commerce services?'
unique_freq = df[freq_col].unique()
print(f"Unique frequency values:")
for freq in unique_freq:
    print(f"  - '{freq}'")

print("\n" + "="*100)
print("5. SUMMARY")
print("="*100)

print(f"\nTotal issues found: {len(issues_found)}")
if issues_found:
    print("\nIssues:")
    for i, issue in enumerate(issues_found, 1):
        print(f"  {i}. {issue}")
    print("\n⚠️  RECOMMENDATION: Create a data cleaning script")
else:
    print("\n✓ Data is well-normalized!")
    print("✓ No major standardization issues found")

print("\n" + "="*100)
print("6. WOULD YOU LIKE TO APPLY NORMALIZATION?")
print("="*100)

print("\nIf issues were found, I can create a script to:")
print("  1. Standardize platform names")
print("  2. Remove extra whitespace")
print("  3. Fix case variations")
print("  4. Create a clean version: responses_cleaned.xlsx")
print("\nThis will NOT modify the original file.")

print("\n" + "="*100)
print("CHECK COMPLETE")
print("="*100)
