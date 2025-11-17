#!/bin/bash

echo "=========================================="
echo "Quick Commerce Analysis - Complete Suite"
echo "=========================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing required packages..."
    pip install pandas openpyxl matplotlib seaborn scipy
else
    echo "Virtual environment found. Activating..."
    source venv/bin/activate
fi

echo ""
echo "Step 1: Data Exploration"
echo "========================"
python explore_data.py

echo ""
echo ""
echo "Step 2: Category Preference Analysis"
echo "====================================="
python platform_category_analysis.py

echo ""
echo ""
echo "Step 3: Benefits/Ratings Analysis"
echo "=================================="
python platform_benefits_analysis.py

echo ""
echo ""
echo "Step 4: Creating Visualizations"
echo "==============================="
python create_visualizations.py

echo ""
echo ""
echo "Step 5: Usage Behavior & Statistical Tests"
echo "==========================================="
python usage_behavior_analysis.py

echo ""
echo ""
echo "=========================================="
echo "ANALYSIS COMPLETE!"
echo "=========================================="
echo ""
echo "Generated Files:"
echo "----------------"
echo ""
echo "CSV Data Files (in results/ folder):"
echo "  - platform_category_tier_analysis.csv"
echo "  - platform_benefits_tier_analysis.csv"
echo "  - platform_benefits_overall_analysis.csv"
echo "  - usage_behavior_summary.csv"
echo "  - statistical_tests.csv"
echo ""
echo "Charts (in visualizations/ folder):"
echo "  - platform_by_category_overall.png"
echo "  - platform_by_category_tier_comparison.png"
echo "  - platform_ratings_heatmap.png"
echo "  - platform_ratings_comparison.png"
echo "  - platform_ratings_tier_comparison.png"
echo "  - platform_market_share_by_category.png"
echo ""
echo "Reports:"
echo "  - ANALYSIS_SUMMARY.md (Comprehensive findings)"
echo ""
echo "Open the 'results/' and 'visualizations/' folders to view outputs!"
echo "=========================================="
