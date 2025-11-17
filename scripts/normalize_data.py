import pandas as pd
import numpy as np

print("="*100)
print("DATA NORMALIZATION SCRIPT")
print("="*100)

# Read original data
df = pd.read_excel('responses.xlsx')
print(f"\n✓ Loaded {len(df)} responses from responses.xlsx")

# Define normalization rules
normalization_rules = {
    # Flipkart variations
    'Flipkart in minutes': 'Flipkart minutes',
    'Flipkart Minutes': 'Flipkart minutes',

    # BigBasket variations
    'Big Basket': 'BigBasket Now',

    # Swiggy variations (if any)
    'Swiggy instamart': 'Swiggy Instamart',
    'Swiggy': 'Swiggy Instamart',
}

print("\nNormalization rules:")
print("-" * 80)
for old, new in normalization_rules.items():
    print(f"  '{old}' → '{new}'")

# Function to normalize a single value
def normalize_value(value):
    """Normalize a single cell value"""
    if pd.isna(value):
        return value

    # Convert to string
    value_str = str(value)

    # Split by comma for multi-select fields
    parts = [p.strip() for p in value_str.split(',')]

    # Apply normalization rules to each part
    normalized_parts = []
    for part in parts:
        # Apply normalization rule if exists
        normalized = normalization_rules.get(part, part)
        normalized_parts.append(normalized)

    # Rejoin with comma
    return ', '.join(normalized_parts)

# Platform preference columns
platform_columns = [
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Groceries/Fresh Produce]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Packaged Food/Beverages]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Personal Care/Cosmetics]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Home/Kitchen Essentials]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Electronics/Accessories]',
    'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Medicines/Healthcare]',
    'Which platform do you personally find best overall (value + speed + trust)?'
]

print("\n" + "="*100)
print("APPLYING NORMALIZATIONS")
print("="*100)

changes_made = 0
column_changes = {}

# Apply normalization to each platform column
for col in platform_columns:
    if col in df.columns:
        print(f"\nProcessing: {col[:60]}...")

        col_changes = 0
        for idx in df.index:
            original = df.loc[idx, col]
            normalized = normalize_value(original)

            if str(original) != str(normalized):
                df.loc[idx, col] = normalized
                col_changes += 1
                changes_made += 1

        column_changes[col] = col_changes
        print(f"  → {col_changes} values normalized")

print("\n" + "="*100)
print("NORMALIZATION SUMMARY")
print("="*100)

print(f"\nTotal values normalized: {changes_made}")
print("\nChanges by column:")
for col, count in column_changes.items():
    if count > 0:
        short_name = col.split('[')[-1].strip(']') if '[' in col else col[:50]
        print(f"  {short_name}: {count} changes")

# Save cleaned data
output_file = 'responses_cleaned.xlsx'
df.to_excel(output_file, index=False)
print(f"\n✓ Cleaned data saved to: {output_file}")

print("\n" + "="*100)
print("VERIFICATION")
print("="*100)

# Verify normalization
print("\nVerifying normalized platform names...")

all_platforms = set()
for col in platform_columns:
    if col in df.columns:
        for value in df[col].dropna():
            platforms = [p.strip() for p in str(value).split(',')]
            all_platforms.update(platforms)

sorted_platforms = sorted(all_platforms)
print(f"\nPlatform names after normalization ({len(sorted_platforms)} unique):")
for platform in sorted_platforms:
    print(f"  - '{platform}'")

# Check if normalization was successful
print("\n" + "="*100)
print("STATUS CHECK")
print("="*100)

issues_found = []

# Check for variations still present
case_variations = {}
for platform in all_platforms:
    lower = platform.lower()
    if lower not in case_variations:
        case_variations[lower] = []
    case_variations[lower].append(platform)

print("\nChecking for remaining case variations...")
for lower, variations in case_variations.items():
    if len(variations) > 1:
        print(f"  ⚠️  Still found: {variations}")
        issues_found.append(f"Case variation: {variations}")

if not issues_found:
    print("  ✓ No case variations remain")

# Check for Flipkart variations
flipkart_variants = [p for p in all_platforms if 'flipkart' in p.lower()]
if len(flipkart_variants) > 1:
    print(f"\n  ⚠️  Multiple Flipkart variants still exist: {flipkart_variants}")
    issues_found.append(f"Flipkart variants: {flipkart_variants}")
elif len(flipkart_variants) == 1:
    print(f"\n  ✓ Flipkart normalized to: '{flipkart_variants[0]}'")

# Check for BigBasket variations
bigbasket_variants = [p for p in all_platforms if 'bigbasket' in p.lower() or 'big basket' in p.lower()]
if len(bigbasket_variants) > 1:
    print(f"  ⚠️  Multiple BigBasket variants still exist: {bigbasket_variants}")
    issues_found.append(f"BigBasket variants: {bigbasket_variants}")
elif len(bigbasket_variants) == 1:
    print(f"  ✓ BigBasket normalized to: '{bigbasket_variants[0]}'")

print("\n" + "="*100)
print("FINAL STATUS")
print("="*100)

if not issues_found:
    print("\n✅ SUCCESS! Data is fully normalized")
    print(f"✓ {changes_made} values were standardized")
    print(f"✓ Clean data saved to: {output_file}")
    print("\n📊 You can now use 'responses_cleaned.xlsx' for analysis")
else:
    print(f"\n⚠️  {len(issues_found)} issues still found:")
    for issue in issues_found:
        print(f"  - {issue}")
    print("\nSome manual review may be needed.")

print("\n" + "="*100)
print("NEXT STEPS")
print("="*100)

print("\n1. Review the cleaned file: responses_cleaned.xlsx")
print("2. Update analysis scripts to use 'responses_cleaned.xlsx' instead of 'responses.xlsx'")
print("3. Or, keep using 'responses.xlsx' if minimal changes were made")
print("\nOriginal file 'responses.xlsx' remains unchanged.")

print("\n" + "="*100)
print("NORMALIZATION COMPLETE")
print("="*100)
