# Quick Commerce Platform Analysis

> Comprehensive analysis of quick commerce platform preferences and performance across Indian city tiers

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: Private](https://img.shields.io/badge/License-Private-red.svg)]()

## 📊 Project Overview

This project analyzes **130 survey responses** to understand:
- Platform preferences across 6 product categories
- Platform performance ratings on 6 key benefits
- Usage behavior patterns and statistical significance
- How these patterns vary between Tier-1 and Tier-2/3 cities in India

### Key Platforms Analyzed
- **Blinkit**
- **Swiggy Instamart**
- **Zepto**
- BigBasket Now
- Flipkart Minutes

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Survey data file: `responses.xlsx`

### Installation & Run

```bash
# Clone the repository
git clone <your-repo-url>
cd analysis-nov

# Run complete analysis (automated)
chmod +x run_complete_analysis.sh
./run_complete_analysis.sh
```

That's it! All analysis runs automatically.

---

## 📁 Project Structure

```
analysis-nov/
├── responses.xlsx                      # Input: Survey data (130 responses)
│
├── results/                            # Output: CSV data files
│   ├── platform_category_tier_analysis.csv
│   ├── platform_benefits_tier_analysis.csv
│   ├── platform_benefits_overall_analysis.csv
│   ├── usage_behavior_summary.csv
│   └── statistical_tests.csv
│
├── visualizations/                     # Output: Charts (PNG, 300 DPI)
│   ├── platform_by_category_overall.png
│   ├── platform_by_category_tier_comparison.png
│   ├── platform_ratings_heatmap.png
│   ├── platform_ratings_comparison.png
│   ├── platform_ratings_tier_comparison.png
│   └── platform_market_share_by_category.png
│
├── Analysis Scripts/
│   ├── explore_data.py                 # Data exploration
│   ├── platform_category_analysis.py   # Category preference analysis
│   ├── platform_benefits_analysis.py   # Benefits/ratings analysis
│   ├── usage_behavior_analysis.py      # Usage behavior & chi-square tests
│   └── create_visualizations.py        # Chart generation
│
├── Documentation/
│   ├── ANALYSIS_SUMMARY.md             # Comprehensive findings report
│   ├── SETUP_GUIDE.md                  # Non-technical setup guide
│   ├── COMPARISON_R_vs_PYTHON.md       # Comparison with R analysis
│   └── README.md                       # Technical documentation
│
└── run_complete_analysis.sh            # Master automation script
```

---

## 📈 Key Findings

### 1. Platform Dominance
- **Blinkit leads ALL categories** (61-71% preference)
- **Stronger in Tier-2** cities (70-83% vs 59-68% in Tier-1)
- Swiggy Instamart is competitive in Packaged Food (44%) and Medicines (40%)

### 2. Performance Ratings
- **Blinkit:** Best overall satisfaction (4.06/5), delivery (4.04/5)
- **Weakness:** All platforms struggle with refund reliability (~3.4-3.5/5)
- **Pricing perception:** Blinkit's weakest attribute (3.19/5)

### 3. Usage Behavior
- **71.5%** use quick commerce multiple times a week
- **54.3%** have AOV of ₹200-400 per transaction
- **80.3%** cite convenience as main reason (vs 15% speed)

### 4. Tier Differences
- **Zepto performs BETTER in Tier-2** (+0.42 on trustworthiness)
- **Swiggy performs WORSE in Tier-2** (-0.32 on satisfaction)
- Chi-square tests show no statistically significant tier differences (p > 0.05)

---

## 📊 Outputs Generated

### Data Files (CSV)
| File | Description | Use Case |
|------|-------------|----------|
| `platform_category_tier_analysis.csv` | Category preferences by tier | Excel pivot tables |
| `platform_benefits_tier_analysis.csv` | Ratings data by tier | Statistical analysis |
| `platform_benefits_overall_analysis.csv` | Overall performance summary | Executive dashboard |
| `usage_behavior_summary.csv` | Frequency, AOV, reasons | Behavioral insights |
| `statistical_tests.csv` | Chi-square test results | Significance testing |

### Visualizations (PNG, 300 DPI)
1. **Category preferences** - Bar charts for 6 categories
2. **Tier comparison** - Tier-1 vs Tier-2 side-by-side
3. **Ratings heatmap** - Color-coded performance matrix
4. **Platform comparison** - Benefits across all platforms
5. **Tier rating differences** - How ratings vary by tier
6. **Market share** - Share of mentions by category

---

## 🔬 Analysis Methodology

### Data Processing
- **Multi-select parsing:** Comma-separated platform choices
- **Likert scale conversion:** 1-5 numeric mapping
- **Tier segmentation:** Tier-1 vs Tier-2 (Tier-3 excluded, n=1)

### Statistical Methods
- Cross-tabulation analysis
- Percentage distributions
- Mean/median score calculations
- Chi-square tests for independence (α = 0.05)

### Tools & Libraries
- **Python 3.13**
- **pandas:** Data manipulation
- **matplotlib/seaborn:** Visualizations
- **scipy:** Statistical tests
- **openpyxl:** Excel file reading

---

## 📖 Documentation

| Document | For | Description |
|----------|-----|-------------|
| [ANALYSIS_SUMMARY.md](ANALYSIS_SUMMARY.md) | Stakeholders | Complete findings with insights |
| [SETUP_GUIDE.md](SETUP_GUIDE.md) | Non-coders | Step-by-step setup instructions |
| [README.md](README.md) | Developers | Technical documentation |
| [COMPARISON_R_vs_PYTHON.md](COMPARISON_R_vs_PYTHON.md) | Analysts | R vs Python analysis comparison |

---

## 🎯 Use Cases

### For Business Analysts
- Open CSV files in Excel for custom analysis
- Use visualizations in presentations
- Reference ANALYSIS_SUMMARY.md for insights

### For Data Scientists
- Extend analysis with additional tests
- Modify Python scripts for custom metrics
- Add new visualizations

### For Stakeholders
- Read ANALYSIS_SUMMARY.md for findings
- View charts in visualizations/ folder
- Share as PDF or presentation

---

## 🔄 Reproducing the Analysis

The analysis is **100% reproducible**:

1. **Same data → Same results**
   - All randomness removed
   - Deterministic processing

2. **Transparent methodology**
   - All code is readable and commented
   - Step-by-step console output

3. **Version controlled**
   - Git tracks all changes
   - Easy to audit

---

## 📊 Sample Size & Validity

- **Total responses:** 130
- **Tier-1:** 103 (79.2%) - Robust
- **Tier-2:** 26 (20.0%) - Adequate
- **Tier-3:** 1 (0.8%) - Excluded from analysis

**Response quality:**
- Missing data: 3-50 per variable (acceptable)
- Consistency checks passed
- Multi-select responses validated

---

## 🤝 Contributing

This is a private analysis project. For questions or collaboration:
1. Review existing documentation
2. Check code comments in Python scripts
3. Refer to SETUP_GUIDE.md for usage

---

## 📄 License

**Private Repository** - All rights reserved.

This analysis is proprietary and confidential.

---

## 📞 Contact

For questions about methodology or findings, refer to:
- `ANALYSIS_SUMMARY.md` for insights
- Python script comments for technical details
- `SETUP_GUIDE.md` for usage instructions

---

## 🏆 Achievements

- ✅ Analyzed 130 responses across 41 variables
- ✅ Generated 6 publication-ready visualizations
- ✅ Created 5 structured data outputs
- ✅ Automated entire analysis pipeline
- ✅ Comprehensive documentation for all audiences

---

**Analysis Date:** November 2025
**Tools:** Python 3.13, pandas, matplotlib, seaborn, scipy
**Data:** Quick Commerce Survey (n=130)
