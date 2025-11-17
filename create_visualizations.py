import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)

# Read the CSV files we generated
category_df = pd.read_csv('results/platform_category_tier_analysis.csv')
benefits_df = pd.read_csv('results/platform_benefits_tier_analysis.csv')
benefits_overall_df = pd.read_csv('results/platform_benefits_overall_analysis.csv')

print("Creating visualizations...")

# 1. Platform Preferences by Category (Overall)
print("\n1. Creating platform preferences by category chart...")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Platform Preferences by Product Category', fontsize=16, fontweight='bold')

categories = category_df['Category'].unique()
platforms_order = ['Blinkit', 'Swiggy Instamart', 'Zepto', 'BigBasket Now', 'Flipkart minutes']

for idx, category in enumerate(categories):
    ax = axes[idx // 3, idx % 3]

    # Get data for this category - overall (sum across all tiers)
    cat_data = category_df[category_df['Category'] == category]
    platform_totals = cat_data.groupby('Platform')['Mentions'].sum().reset_index()

    # Sort by mentions
    platform_totals = platform_totals.sort_values('Mentions', ascending=False)

    # Create bar chart
    bars = ax.bar(range(len(platform_totals)), platform_totals['Mentions'],
                   color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'])

    ax.set_xticks(range(len(platform_totals)))
    ax.set_xticklabels(platform_totals['Platform'], rotation=45, ha='right', fontsize=9)
    ax.set_ylabel('Number of Mentions', fontsize=10)
    ax.set_title(category, fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)

    # Add value labels on bars
    for i, (bar, value) in enumerate(zip(bars, platform_totals['Mentions'])):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(value)}',
                ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig('visualizations/platform_by_category_overall.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/platform_by_category_overall.png")

# 2. Platform Preferences by Category - Tier Comparison
print("\n2. Creating tier comparison by category...")

categories_to_plot = ['Groceries', 'Packaged Food', 'Personal Care', 'Home/Kitchen']
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Platform Preferences by Category: Tier-1 vs Tier-2 Comparison', fontsize=16, fontweight='bold')

for idx, category in enumerate(categories_to_plot):
    ax = axes[idx // 2, idx % 2]

    # Get data for this category
    cat_data = category_df[(category_df['Category'] == category) &
                            (category_df['Tier'].isin(['Tier-1', 'Tier-2']))]

    # Pivot to get Tier-1 vs Tier-2 side by side
    pivot_data = cat_data.pivot_table(index='Platform', columns='Tier',
                                       values='Percentage', fill_value=0)

    # Filter to top platforms
    if 'Tier-1' in pivot_data.columns:
        top_platforms = pivot_data['Tier-1'].sort_values(ascending=False).head(4).index
        pivot_data = pivot_data.loc[top_platforms]

    # Create grouped bar chart
    x = np.arange(len(pivot_data))
    width = 0.35

    if 'Tier-1' in pivot_data.columns:
        bars1 = ax.bar(x - width/2, pivot_data['Tier-1'], width, label='Tier-1',
                       color='#FF6B6B', alpha=0.8)

    if 'Tier-2' in pivot_data.columns:
        bars2 = ax.bar(x + width/2, pivot_data['Tier-2'], width, label='Tier-2',
                       color='#4ECDC4', alpha=0.8)

    ax.set_xlabel('Platform', fontsize=10)
    ax.set_ylabel('Preference %', fontsize=10)
    ax.set_title(category, fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(pivot_data.index, rotation=45, ha='right', fontsize=9)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('visualizations/platform_by_category_tier_comparison.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/platform_by_category_tier_comparison.png")

# 3. Platform Ratings Heatmap
print("\n3. Creating platform ratings heatmap...")

fig, axes = plt.subplots(1, 3, figsize=(20, 6))
fig.suptitle('Platform Performance Ratings by Benefit (Overall)', fontsize=16, fontweight='bold')

platforms = ['Blinkit', 'Swiggy Instamart', 'Zepto']
benefits = ['On-time delivery', 'Product quality', 'Prices & discounts',
            'Refund reliability', 'Trustworthiness', 'Overall satisfaction']

for idx, platform in enumerate(platforms):
    ax = axes[idx]

    platform_data = benefits_overall_df[benefits_overall_df['Platform'] == platform]

    # Create matrix
    matrix = platform_data.set_index('Benefit')['Mean_Score'].reindex(benefits)

    # Create heatmap
    im = ax.imshow([matrix.values], cmap='RdYlGn', aspect='auto', vmin=1, vmax=5)

    # Set ticks
    ax.set_xticks(np.arange(len(benefits)))
    ax.set_xticklabels(benefits, rotation=45, ha='right', fontsize=9)
    ax.set_yticks([0])
    ax.set_yticklabels([platform], fontsize=11, fontweight='bold')

    # Add text annotations
    for i, benefit in enumerate(benefits):
        text = ax.text(i, 0, f'{matrix.values[i]:.2f}',
                      ha="center", va="center", color="black", fontsize=10, fontweight='bold')

    ax.set_title(f'{platform}', fontsize=12, fontweight='bold')

# Add colorbar
cbar = fig.colorbar(im, ax=axes.ravel().tolist(), orientation='horizontal',
                     fraction=0.05, pad=0.15)
cbar.set_label('Mean Rating (1-5)', fontsize=11)

plt.tight_layout()
plt.savefig('visualizations/platform_ratings_heatmap.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/platform_ratings_heatmap.png")

# 4. Platform Ratings Comparison - Overall
print("\n4. Creating overall platform ratings comparison...")

fig, ax = plt.subplots(figsize=(14, 8))

benefits_pivot = benefits_overall_df.pivot(index='Benefit', columns='Platform', values='Mean_Score')
benefits_pivot = benefits_pivot.reindex(benefits)

x = np.arange(len(benefits))
width = 0.25

bars1 = ax.bar(x - width, benefits_pivot['Blinkit'], width, label='Blinkit',
               color='#FF6B6B', alpha=0.8)
bars2 = ax.bar(x, benefits_pivot['Swiggy Instamart'], width, label='Swiggy Instamart',
               color='#4ECDC4', alpha=0.8)
bars3 = ax.bar(x + width, benefits_pivot['Zepto'], width, label='Zepto',
               color='#45B7D1', alpha=0.8)

ax.set_xlabel('Benefit/Attribute', fontsize=12, fontweight='bold')
ax.set_ylabel('Mean Rating (1-5)', fontsize=12, fontweight='bold')
ax.set_title('Platform Performance Comparison Across Key Benefits', fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(benefits, rotation=45, ha='right', fontsize=10)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)
ax.axhline(y=3.0, color='gray', linestyle='--', alpha=0.5, label='Neutral (3.0)')

# Add value labels
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        if not np.isnan(height):
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}',
                   ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig('visualizations/platform_ratings_comparison.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/platform_ratings_comparison.png")

# 5. Tier Comparison for Ratings
print("\n5. Creating tier comparison for ratings...")

fig, axes = plt.subplots(1, 3, figsize=(20, 6))
fig.suptitle('Platform Ratings: Tier-1 vs Tier-2 Comparison', fontsize=16, fontweight='bold')

for idx, platform in enumerate(platforms):
    ax = axes[idx]

    platform_data = benefits_df[(benefits_df['Platform'] == platform) &
                                 (benefits_df['Tier'].isin(['Tier-1', 'Tier-2']))]

    pivot_data = platform_data.pivot_table(index='Benefit', columns='Tier',
                                            values='Mean_Score', fill_value=0)
    pivot_data = pivot_data.reindex(benefits)

    x = np.arange(len(benefits))
    width = 0.35

    if 'Tier-1' in pivot_data.columns:
        bars1 = ax.bar(x - width/2, pivot_data['Tier-1'], width, label='Tier-1',
                      color='#FF6B6B', alpha=0.8)

    if 'Tier-2' in pivot_data.columns:
        bars2 = ax.bar(x + width/2, pivot_data['Tier-2'], width, label='Tier-2',
                      color='#4ECDC4', alpha=0.8)

    ax.set_xlabel('Benefit', fontsize=10)
    ax.set_ylabel('Mean Rating', fontsize=10)
    ax.set_title(platform, fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(benefits, rotation=45, ha='right', fontsize=8)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    ax.axhline(y=3.0, color='gray', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('visualizations/platform_ratings_tier_comparison.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/platform_ratings_tier_comparison.png")

# 6. Top Platform by Category - Stacked Percentage
print("\n6. Creating market share by category...")

fig, ax = plt.subplots(figsize=(14, 8))

# Get top 3 platforms overall
top_platforms = ['Blinkit', 'Swiggy Instamart', 'Zepto']

# Create data for stacking
category_platform_data = []
for category in categories:
    cat_data = category_df[category_df['Category'] == category]
    total_mentions = cat_data['Mentions'].sum()

    for platform in top_platforms:
        platform_mentions = cat_data[cat_data['Platform'] == platform]['Mentions'].sum()
        percentage = (platform_mentions / total_mentions * 100) if total_mentions > 0 else 0
        category_platform_data.append({
            'Category': category,
            'Platform': platform,
            'Percentage': percentage
        })

stack_df = pd.DataFrame(category_platform_data)
stack_pivot = stack_df.pivot(index='Category', columns='Platform', values='Percentage')
stack_pivot = stack_pivot.fillna(0)

stack_pivot.plot(kind='bar', stacked=False, ax=ax,
                  color=['#FF6B6B', '#4ECDC4', '#45B7D1'], alpha=0.8, width=0.7)

ax.set_xlabel('Product Category', fontsize=12, fontweight='bold')
ax.set_ylabel('Market Share (%)', fontsize=12, fontweight='bold')
ax.set_title('Platform Market Share by Product Category', fontsize=14, fontweight='bold')
ax.legend(title='Platform', fontsize=10, title_fontsize=11)
ax.grid(axis='y', alpha=0.3)
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.savefig('visualizations/platform_market_share_by_category.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/platform_market_share_by_category.png")

print("\n" + "="*80)
print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
print("="*80)
print("\nGenerated files in visualizations/ folder:")
print("  1. platform_by_category_overall.png")
print("  2. platform_by_category_tier_comparison.png")
print("  3. platform_ratings_heatmap.png")
print("  4. platform_ratings_comparison.png")
print("  5. platform_ratings_tier_comparison.png")
print("  6. platform_market_share_by_category.png")
