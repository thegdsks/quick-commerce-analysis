# Quick Commerce Platform Analysis

## Overview

This analysis examines 130 survey responses to understand platform preferences across different product categories and benefits, comparing patterns between Tier-1 and Tier-2/3 cities.

## Quick Start

### Option 1: Run Complete Analysis (Recommended)

```bash
chmod +x run_complete_analysis.sh
./run_complete_analysis.sh
```

This will automatically:
1. Create/activate virtual environment
2. Install required packages
3. Run all analysis scripts
4. Generate all CSV files and visualizations

### Option 2: Run Individual Scripts

```bash
# Activate virtual environment
source venv/bin/activate

# Run individual analyses
python explore_data.py
python platform_category_analysis.py
python platform_benefits_analysis.py
python create_visualizations.py
```

## Prerequisites

- Python 3.9 or higher
- Excel file: `responses.xlsx` (must be in the same directory)

## Required Python Packages

All packages will be installed automatically by the master script. If installing manually:

```bash
pip install pandas openpyxl matplotlib seaborn scipy numpy
```

## Analysis Components

### 1. Data Exploration (`explore_data.py`)

**Purpose:** Initial data inspection and validation

**Output:**
- Console output showing:
  - Data structure (130 rows × 41 columns)
  - Column names and data types
  - Missing value analysis
  - Unique values per column

**Key Findings:**
- 130 total responses
- 103 Tier-1, 26 Tier-2, 1 Tier-3
- Multi-select platform preferences
- Likert scale ratings (1-5)

### 2. Category Preference Analysis (`platform_category_analysis.py`)

**Purpose:** Analyze platform preferences across 6 product categories

**Categories Analyzed:**
1. Groceries/Fresh Produce
2. Packaged Food/Beverages
3. Personal Care/Cosmetics
4. Home/Kitchen Essentials
5. Electronics/Accessories
6. Medicines/Healthcare

**Methodology:**
- Parses comma-separated multi-select responses
- Counts platform mentions per category
- Calculates preference percentages
- Segments by city tier (Tier-1 vs Tier-2)

**Output Files:**
- `platform_category_tier_analysis.csv`
  - Columns: Category, Tier, Platform, Mentions, Total_Responses, Percentage
  - Detailed breakdown for each category-tier-platform combination

**Console Output:**
- Overall platform preferences by category
- Tier-wise breakdown (Tier-1 vs Tier-2)
- Top platform comparison table
- Summary statistics

**Key Findings:**
- Blinkit dominates ALL categories (61-71% preference)
- Blinkit's dominance is STRONGER in Tier-2 (70-83%)
- Swiggy Instamart is more competitive in Tier-1
- Zepto shows similar or better performance in Tier-2

### 3. Benefits/Ratings Analysis (`platform_benefits_analysis.py`)

**Purpose:** Analyze platform performance on key attributes

**Benefits/Attributes Analyzed:**
1. On-time delivery
2. Product quality
3. Prices & discounts
4. Refund reliability
5. Trustworthiness
6. Overall satisfaction

**Platforms Evaluated:**
- Blinkit
- Swiggy Instamart
- Zepto

**Methodology:**
- Converts Likert scale to numeric (1-5)
- Calculates mean scores and standard statistics
- Computes positive % (Agree + Strongly Agree)
- Compares performance across tiers

**Output Files:**
1. `platform_benefits_tier_analysis.csv`
   - Columns: Tier, Platform, Benefit, Mean_Score, Median_Score, Response_Count, Positive_Pct, Strongly_Agree_Pct, Agree_Pct
   - Tier-wise detailed breakdown

2. `platform_benefits_overall_analysis.csv`
   - Same structure but overall (non-tier-segmented)
   - Overall performance summary

**Console Output:**
- Overall ratings by platform and benefit
- Tier-wise ratings (Tier-1 vs Tier-2)
- Best rated attributes per platform
- Weakest rated attributes per platform
- Tier comparison differences

**Key Findings:**
- Blinkit leads: Overall satisfaction (4.06), On-time delivery (4.04), Trust (3.99)
- Blinkit weakness: Prices & discounts (3.19) ⚠️
- Universal weakness: Refund reliability (all platforms ~3.4-3.5)
- Zepto performs BETTER in Tier-2 than Tier-1 (unusual pattern)
- Swiggy performs WORSE in Tier-2 across all attributes

### 4. Visualizations (`create_visualizations.py`)

**Purpose:** Generate professional charts and graphs

**Visualizations Generated:**

1. **platform_by_category_overall.png**
   - Bar charts showing platform preferences for each category
   - 6 subplots (one per category)
   - Shows total mentions across all tiers

2. **platform_by_category_tier_comparison.png**
   - Grouped bar charts comparing Tier-1 vs Tier-2
   - 4 categories (top categories)
   - Side-by-side comparison

3. **platform_ratings_heatmap.png**
   - Heatmap showing mean ratings (1-5 scale)
   - Color-coded performance (red-yellow-green)
   - One panel per platform

4. **platform_ratings_comparison.png**
   - Grouped bar chart comparing all platforms
   - All 6 benefits side-by-side
   - Includes value labels

5. **platform_ratings_tier_comparison.png**
   - Tier-1 vs Tier-2 rating comparison
   - One panel per platform
   - Shows rating differences by tier

6. **platform_market_share_by_category.png**
   - Market share visualization
   - Top 3 platforms across categories
   - Grouped bar chart format

**Methodology:**
- Uses seaborn and matplotlib
- Professional color schemes
- High resolution (300 DPI)
- Value labels for clarity

## Output Files Summary

### CSV Data Files (Machine Readable)

| File | Rows | Description |
|------|------|-------------|
| `platform_category_tier_analysis.csv` | ~100 | Category preferences by tier |
| `platform_benefits_tier_analysis.csv` | ~60 | Ratings by tier and benefit |
| `platform_benefits_overall_analysis.csv` | 18 | Overall ratings summary |

### Visualization Files (PNG, 300 DPI)

| File | Type | Shows |
|------|------|-------|
| `platform_by_category_overall.png` | Bar charts | Category preferences (overall) |
| `platform_by_category_tier_comparison.png` | Grouped bars | Tier-1 vs Tier-2 comparison |
| `platform_ratings_heatmap.png` | Heatmap | Performance ratings by benefit |
| `platform_ratings_comparison.png` | Grouped bars | Platform comparison across benefits |
| `platform_ratings_tier_comparison.png` | Grouped bars | Tier differences in ratings |
| `platform_market_share_by_category.png` | Grouped bars | Market share by category |

### Documentation

| File | Description |
|------|-------------|
| `ANALYSIS_SUMMARY.md` | Comprehensive analysis report with findings |
| `README.md` | This file - usage instructions |

## Key Research Questions Answered

### Q1: Do different platforms dominate different categories?

**Answer: NO**
- Blinkit dominates ALL 6 categories (61-71% preference)
- However, Swiggy is competitive in:
  - Packaged Food/Beverages (44% in Tier-1)
  - Medicines/Healthcare (40% in Tier-1)

### Q2: Do different platforms excel at different benefits?

**Answer: YES**
- **Blinkit:** Best for delivery speed (4.04), trust (3.99), satisfaction (4.06)
- **Swiggy:** More balanced, stronger pricing perception (3.69)
- **Zepto:** Strong delivery speed (3.71), emerging player
- **All platforms:** Weak on refund reliability (~3.4-3.5)

### Q3: Do patterns vary across city tiers?

**Answer: YES - Significantly**
- **Blinkit:** 10-15 percentage points STRONGER in Tier-2 (70-83% vs 59-68%)
- **Swiggy:** Much WEAKER in Tier-2 (lower ratings, lower preference)
- **Zepto:** BETTER ratings in Tier-2 than Tier-1 (unusual!)

## Statistical Methods

### Analysis Techniques Used

1. **Frequency Analysis**
   - Platform mention counts
   - Percentage distributions

2. **Cross-Tabulation**
   - Category × Platform × Tier breakdowns
   - Multi-dimensional analysis

3. **Descriptive Statistics**
   - Mean, median scores
   - Positive response percentages
   - Response counts

4. **Comparative Analysis**
   - Tier-wise comparisons
   - Platform-wise comparisons
   - Difference calculations

### Data Quality Notes

- **Missing Data:**
  - Category preferences: 3-50 missing (varies by category)
  - Ratings: 12-49 missing (varies by platform)
  - Tier-3 has only 1 response (excluded from comparisons)

- **Sample Size:**
  - Tier-1: n=103 (robust)
  - Tier-2: n=26 (adequate for analysis)
  - Tier-3: n=1 (insufficient)

## How to Present to Client

### 1. Executive Summary
Start with: `ANALYSIS_SUMMARY.md`
- Shows clear findings
- Includes methodology section
- Professional formatting

### 2. Show the Code
Demonstrate reproducibility:
```bash
./run_complete_analysis.sh
```
- Proves analysis is transparent
- Shows systematic approach
- Builds credibility

### 3. Present Visualizations
Use the 6 PNG files in sequence:
1. Overall category preferences
2. Tier comparisons
3. Rating heatmaps
4. Performance comparisons
5. Tier differences
6. Market share

### 4. Share Data Files
Provide CSV files for their own analysis:
- Platform category analysis
- Benefits/ratings analysis
- They can slice and dice as needed

## Troubleshooting

### Issue: "Module not found" error
**Solution:**
```bash
source venv/bin/activate
pip install pandas openpyxl matplotlib seaborn scipy
```

### Issue: "File not found: responses.xlsx"
**Solution:** Ensure `responses.xlsx` is in the same directory as the scripts

### Issue: Visualizations don't appear
**Solution:** Files are saved as PNG, not displayed. Check directory for:
- `platform_*.png` files

### Issue: Permission denied on run_complete_analysis.sh
**Solution:**
```bash
chmod +x run_complete_analysis.sh
```

## Project Structure

```
analysis-nov/
├── responses.xlsx                               # Input data
├── README.md                                    # This file
├── ANALYSIS_SUMMARY.md                          # Findings report
├── run_complete_analysis.sh                     # Master script
├── explore_data.py                              # Data exploration
├── platform_category_analysis.py                # Category analysis
├── platform_benefits_analysis.py                # Benefits analysis
├── create_visualizations.py                     # Chart generation
├── platform_category_tier_analysis.csv          # Output: Category data
├── platform_benefits_tier_analysis.csv          # Output: Benefits data
├── platform_benefits_overall_analysis.csv       # Output: Overall ratings
├── platform_by_category_overall.png             # Chart 1
├── platform_by_category_tier_comparison.png     # Chart 2
├── platform_ratings_heatmap.png                 # Chart 3
├── platform_ratings_comparison.png              # Chart 4
├── platform_ratings_tier_comparison.png         # Chart 5
├── platform_market_share_by_category.png        # Chart 6
└── venv/                                        # Virtual environment
```

## Contact & Support

For questions about the analysis or methodology, refer to:
- `ANALYSIS_SUMMARY.md` for detailed findings
- Python scripts (well-commented code)
- This README for usage instructions

## Version History

- **v1.0** (November 2025): Initial complete analysis
  - 130 responses analyzed
  - 6 categories × 3 platforms × 2 tiers
  - 6 benefits/attributes evaluated
  - 6 visualizations created

---

*Analysis conducted: November 2025*
*Data: Quick Commerce Survey (n=130)*
*Tools: Python 3.13, pandas, matplotlib, seaborn*
