import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Set style
sns.set_style("whitegrid")

# Read cleaned data
df = pd.read_excel('responses_cleaned.xlsx')

print("Creating enhanced visualizations...")

# Column definitions
category_cols = {
    'Groceries/Fresh Produce': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Groceries/Fresh Produce]',
    'Packaged Food/Beverages': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Packaged Food/Beverages]',
    'Personal Care/Cosmetics': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Personal Care/Cosmetics]',
    'Home/Kitchen Essentials': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Home/Kitchen Essentials]',
    'Electronics/Accessories': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Electronics/Accessories]',
    'Medicines/Healthcare': 'If you had to choose a platform for buying the following, what would you choose? (Select all that apply) [Medicines/Healthcare]'
}

best_overall_col = 'Which platform do you personally find best overall (value + speed + trust)?'

# Parse platforms
def parse_platforms(response):
    if pd.isna(response):
        return []
    return [p.strip() for p in str(response).split(',') if p.strip() and p.strip() != 'None']

# 1. PREFERENCE vs ACTUAL USAGE COMPARISON
print("\n1. Creating preference vs actual usage comparison...")

fig, axes = plt.subplots(3, 2, figsize=(18, 16))
fig.suptitle('Platform Preferences by Category vs "Best Overall" Platform',
             fontsize=18, fontweight='bold', y=0.995)

# Define platform colors for consistency
platform_colors = {
    'Blinkit': '#FF6B6B',
    'Swiggy Instamart': '#4ECDC4',
    'Zepto': '#45B7D1',
    'BigBasket Now': '#FFA07A',
    'Flipkart minutes': '#98D8C8'
}

for idx, (category_name, col_name) in enumerate(category_cols.items()):
    ax = axes[idx // 2, idx % 2]

    # Get category preferences
    category_platforms = []
    for response in df[col_name].dropna():
        category_platforms.extend(parse_platforms(response))

    category_counts = Counter(category_platforms)

    # Filter top 3 platforms for this category
    top_platforms = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)[:3]

    if top_platforms:
        platforms = [p[0] for p in top_platforms]
        counts = [p[1] for p in top_platforms]
        total = len(df[col_name].dropna())
        percentages = [(c/total*100) for c in counts]

        # Create bars
        colors = [platform_colors.get(p, '#999999') for p in platforms]
        bars = ax.barh(range(len(platforms)), percentages, color=colors, alpha=0.8)

        # Add labels
        ax.set_yticks(range(len(platforms)))
        ax.set_yticklabels(platforms, fontsize=11)
        ax.set_xlabel('% of Respondents Who Would Choose', fontsize=10, fontweight='bold')
        ax.set_title(f'{category_name}', fontsize=13, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)

        # Add value labels
        for i, (bar, pct, cnt) in enumerate(zip(bars, percentages, counts)):
            width = bar.get_width()
            ax.text(width + 1, bar.get_y() + bar.get_height()/2.,
                   f'{pct:.1f}% (n={cnt})',
                   ha='left', va='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/category_specific_preferences.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/category_specific_preferences.png")

# 2. ACTUAL "BEST OVERALL" PLATFORM USAGE
print("\n2. Creating best overall platform analysis...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))
fig.suptitle('Actual Platform Usage: "Which Platform Do You Find Best Overall?"',
             fontsize=16, fontweight='bold')

# Overall best platform
best_overall = df[best_overall_col].value_counts()
best_overall = best_overall[best_overall.index != 'All platforms are the same']  # Filter out

# Pie chart
colors_pie = [platform_colors.get(p, '#999999') for p in best_overall.index]
wedges, texts, autotexts = ax1.pie(best_overall.values,
                                     labels=best_overall.index,
                                     autopct='%1.1f%%',
                                     colors=colors_pie,
                                     startangle=90,
                                     textprops={'fontsize': 11, 'fontweight': 'bold'})

ax1.set_title('Platform Market Share\n(Best Overall)', fontsize=13, fontweight='bold')

# Bar chart with counts
bars = ax2.barh(range(len(best_overall)), best_overall.values,
                color=[platform_colors.get(p, '#999999') for p in best_overall.index],
                alpha=0.8)

ax2.set_yticks(range(len(best_overall)))
ax2.set_yticklabels(best_overall.index, fontsize=11)
ax2.set_xlabel('Number of Users', fontsize=11, fontweight='bold')
ax2.set_title('User Count by Platform\n(Best Overall)', fontsize=13, fontweight='bold')
ax2.grid(axis='x', alpha=0.3)

# Add value labels
for i, (bar, value) in enumerate(zip(bars, best_overall.values)):
    width = bar.get_width()
    pct = value / best_overall.sum() * 100
    ax2.text(width + 0.5, bar.get_y() + bar.get_height()/2.,
            f'{value} ({pct:.1f}%)',
            ha='left', va='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/actual_platform_usage_best_overall.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/actual_platform_usage_best_overall.png")

# 3. CATEGORY PREFERENCE HEATMAP
print("\n3. Creating category preference heatmap...")

# Build preference matrix
platforms = ['Blinkit', 'Swiggy Instamart', 'Zepto', 'BigBasket Now', 'Flipkart minutes']
categories = list(category_cols.keys())

preference_matrix = []
for category_name, col_name in category_cols.items():
    row = []
    total = len(df[col_name].dropna())

    for platform in platforms:
        # Count mentions of this platform
        count = sum(1 for response in df[col_name].dropna()
                   if platform in parse_platforms(response))
        percentage = (count / total * 100) if total > 0 else 0
        row.append(percentage)

    preference_matrix.append(row)

# Create heatmap
fig, ax = plt.subplots(figsize=(12, 8))

im = ax.imshow(preference_matrix, cmap='YlOrRd', aspect='auto', vmin=0, vmax=100)

# Set ticks
ax.set_xticks(np.arange(len(platforms)))
ax.set_yticks(np.arange(len(categories)))
ax.set_xticklabels(platforms, rotation=45, ha='right', fontsize=11)
ax.set_yticklabels(categories, fontsize=11)

# Add percentage labels
for i in range(len(categories)):
    for j in range(len(platforms)):
        text = ax.text(j, i, f'{preference_matrix[i][j]:.1f}%',
                      ha="center", va="center", color="black", fontsize=10, fontweight='bold')

# Colorbar
cbar = plt.colorbar(im, ax=ax)
cbar.set_label('% of Respondents Who Would Choose', rotation=270, labelpad=20, fontsize=11)

ax.set_title('Platform Preference Heatmap: "Would Choose" by Category',
            fontsize=14, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('visualizations/preference_heatmap_by_category.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/preference_heatmap_by_category.png")

# 4. PREFERENCE vs ACTUAL: COMPARISON CHART
print("\n4. Creating preference vs actual usage comparison...")

fig, ax = plt.subplots(figsize=(14, 8))

# Get "best overall" percentages
best_counts = df[best_overall_col].value_counts()
best_counts = best_counts[best_counts.index != 'All platforms are the same']
best_total = best_counts.sum()
best_pct = {p: (count/best_total*100) for p, count in best_counts.items()}

# Get average preference across all categories
avg_preference = {}
for platform in platforms:
    total_mentions = 0
    total_possible = 0

    for col_name in category_cols.values():
        for response in df[col_name].dropna():
            if platform in parse_platforms(response):
                total_mentions += 1
        total_possible += len(df[col_name].dropna())

    avg_preference[platform] = (total_mentions / total_possible * 100) if total_possible > 0 else 0

# Create comparison
platforms_to_plot = ['Blinkit', 'Swiggy Instamart', 'Zepto']
x = np.arange(len(platforms_to_plot))
width = 0.35

preference_values = [avg_preference.get(p, 0) for p in platforms_to_plot]
actual_values = [best_pct.get(p, 0) for p in platforms_to_plot]

bars1 = ax.bar(x - width/2, preference_values, width, label='Would Choose (Avg Across Categories)',
              color='#4ECDC4', alpha=0.8)
bars2 = ax.bar(x + width/2, actual_values, width, label='Actually Consider Best Overall',
              color='#FF6B6B', alpha=0.8)

ax.set_xlabel('Platform', fontsize=12, fontweight='bold')
ax.set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
ax.set_title('Preference vs Actual Usage: "Would Choose" vs "Best Overall Platform"',
            fontsize=14, fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(platforms_to_plot, fontsize=11)
ax.legend(fontsize=11, loc='upper right')
ax.grid(axis='y', alpha=0.3)

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{height:.1f}%',
               ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/preference_vs_actual_usage.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/preference_vs_actual_usage.png")

# 5. CATEGORY-SPECIFIC WINNER CHART
print("\n5. Creating category winner comparison...")

fig, ax = plt.subplots(figsize=(14, 8))

# Get top platform for each category
category_winners = []
for category_name, col_name in category_cols.items():
    platforms_count = Counter()
    for response in df[col_name].dropna():
        platforms_count.update(parse_platforms(response))

    if platforms_count:
        top_platform = platforms_count.most_common(1)[0]
        total = len(df[col_name].dropna())
        category_winners.append({
            'category': category_name,
            'platform': top_platform[0],
            'percentage': (top_platform[1] / total * 100),
            'count': top_platform[1]
        })

# Create grouped data
categories = [w['category'] for w in category_winners]
y_pos = np.arange(len(categories))

bars = ax.barh(y_pos, [w['percentage'] for w in category_winners],
              color=[platform_colors.get(w['platform'], '#999999') for w in category_winners],
              alpha=0.8)

ax.set_yticks(y_pos)
ax.set_yticklabels(categories, fontsize=11)
ax.set_xlabel('Market Leader Preference %', fontsize=12, fontweight='bold')
ax.set_title('Market Leader by Category: Top Platform "Would Choose" for Each Category',
            fontsize=14, fontweight='bold')
ax.grid(axis='x', alpha=0.3)

# Add value labels with platform name
for i, (bar, winner) in enumerate(zip(bars, category_winners)):
    width = bar.get_width()
    ax.text(width + 1, bar.get_y() + bar.get_height()/2.,
           f"{winner['platform']}: {winner['percentage']:.1f}%",
           ha='left', va='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/category_winners.png', dpi=300, bbox_inches='tight')
print("   Saved: visualizations/category_winners.png")

print("\n" + "="*80)
print("ENHANCED VISUALIZATIONS CREATED!")
print("="*80)
print("\nNew visualization files:")
print("  1. category_specific_preferences.png - Shows preferences for EACH category")
print("  2. actual_platform_usage_best_overall.png - Shows which platform users actually prefer overall")
print("  3. preference_heatmap_by_category.png - Heatmap of all preferences")
print("  4. preference_vs_actual_usage.png - Compares 'would choose' vs 'best overall'")
print("  5. category_winners.png - Shows market leader for each category")
print("\nThese charts clearly distinguish:")
print("  • What people WOULD CHOOSE for specific categories")
print("  • What platform people ACTUALLY find best overall")
