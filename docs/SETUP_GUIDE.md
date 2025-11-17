# Quick Commerce Analysis - Setup Guide
## For Non-Programmers

This folder contains automated analysis scripts for quick commerce survey data. Follow these simple steps to run the analysis.

---

## 📋 What You Need

1. **A Computer** (Mac, Windows, or Linux)
2. **Python installed** (version 3.9 or newer)
3. **The data file** (`responses.xlsx`) - should already be in this folder

---

## 🚀 Quick Start (3 Simple Steps)

### Step 1: Check if Python is installed

Open Terminal (Mac/Linux) or Command Prompt (Windows) and type:

```bash
python3 --version
```

You should see something like `Python 3.x.x`. If not, install Python from [python.org](https://www.python.org/downloads/)

### Step 2: Navigate to this folder

**On Mac/Linux:**
```bash
cd /path/to/this/folder
```

**On Windows:**
```bash
cd C:\path\to\this\folder
```

### Step 3: Run the analysis

**On Mac/Linux:**
```bash
chmod +x run_complete_analysis.sh
./run_complete_analysis.sh
```

**On Windows:**
```bash
python explore_data.py
python platform_category_analysis.py
python platform_benefits_analysis.py
python create_visualizations.py
```

---

## 📁 What Gets Generated

After running the analysis, you'll find:

### 📊 Charts (in `visualizations/` folder)
1. **platform_by_category_overall.png** - Bar charts showing which platform is preferred for each category
2. **platform_by_category_tier_comparison.png** - Comparing Tier-1 vs Tier-2 cities
3. **platform_ratings_heatmap.png** - Color-coded performance ratings
4. **platform_ratings_comparison.png** - Platform comparison across benefits
5. **platform_ratings_tier_comparison.png** - How ratings differ by city tier
6. **platform_market_share_by_category.png** - Market share visualization

### 📈 Data Files (in `results/` folder)
1. **platform_category_tier_analysis.csv** - Category preferences data
2. **platform_benefits_tier_analysis.csv** - Ratings data by tier
3. **platform_benefits_overall_analysis.csv** - Overall ratings summary

All CSV files can be opened in Excel!

### 📄 Reports
1. **ANALYSIS_SUMMARY.md** - Complete findings and insights
2. **README.md** - Technical documentation
3. **SETUP_GUIDE.md** - This file!

---

## ❓ Troubleshooting

### Problem: "Python not found"
**Solution:** Install Python from https://www.python.org/downloads/

### Problem: "Module not found: pandas"
**Solution:** The script will automatically install required packages when you run it for the first time. Just wait for it to complete.

### Problem: "Permission denied" (Mac/Linux)
**Solution:** Run this first:
```bash
chmod +x run_complete_analysis.sh
```

### Problem: "responses.xlsx not found"
**Solution:** Make sure the Excel file named `responses.xlsx` is in the same folder as these scripts.

---

## 📂 Folder Structure

```
analysis-nov/
├── responses.xlsx                    ← Your survey data (REQUIRED)
├── run_complete_analysis.sh          ← Click/run this file!
│
├── results/                          ← CSV data files appear here
│   ├── platform_category_tier_analysis.csv
│   ├── platform_benefits_tier_analysis.csv
│   └── platform_benefits_overall_analysis.csv
│
├── visualizations/                   ← Charts appear here
│   ├── platform_by_category_overall.png
│   ├── platform_by_category_tier_comparison.png
│   ├── platform_ratings_heatmap.png
│   ├── platform_ratings_comparison.png
│   ├── platform_ratings_tier_comparison.png
│   └── platform_market_share_by_category.png
│
├── ANALYSIS_SUMMARY.md               ← Read the findings here!
├── SETUP_GUIDE.md                    ← This file
└── README.md                         ← Technical documentation
```

---

## 🎯 What Does This Analysis Do?

This automated analysis answers **3 key questions**:

1. **Which platforms dominate which product categories?**
   - Example: Is Blinkit better for groceries? Is Zepto better for medicines?

2. **Which platforms excel at which benefits?**
   - Example: Who has the best delivery speed? Best prices? Best trust?

3. **Do patterns differ between Tier-1 and Tier-2 cities?**
   - Example: Is Swiggy more popular in metros or smaller cities?

---

## 📧 Sharing This Analysis

To share this analysis with someone:

1. **Zip the entire folder:**
   - Right-click the `analysis-nov` folder
   - Select "Compress" (Mac) or "Send to > Compressed folder" (Windows)

2. **Send the zip file** via email or file sharing

3. **Tell them to:**
   - Unzip the folder
   - Read `SETUP_GUIDE.md` (this file)
   - Run `run_complete_analysis.sh`

That's it! They can reproduce all your analysis with one click.

---

## 🔍 Where to Look First

**If you want quick insights:**
→ Open `ANALYSIS_SUMMARY.md`

**If you want charts/graphs:**
→ Open the `visualizations/` folder

**If you want raw data:**
→ Open CSV files in the `results/` folder with Excel

**If you want to understand the code:**
→ Read `README.md`

---

## ⏱️ How Long Does It Take?

- First run: 2-3 minutes (installing packages)
- Subsequent runs: 30 seconds

---

## 💡 Tips

1. **Don't edit `responses.xlsx` while the script is running**
2. **The `venv/` folder is created automatically** - don't delete it
3. **You can run the analysis multiple times** - it's safe and repeatable
4. **Old results are overwritten** - save important files separately if needed

---

## ✅ Success Checklist

After running the script, you should have:
- ✅ 3 CSV files in `results/` folder
- ✅ 6 PNG images in `visualizations/` folder
- ✅ Terminal output showing "ANALYSIS COMPLETE!"

If all three are checked, you're done! 🎉

---

## 📞 Need Help?

If you're still stuck:
1. Make sure `responses.xlsx` exists in this folder
2. Make sure Python 3.9+ is installed
3. Try running each script individually (see Step 3)
4. Check the error message carefully

---

## 🔬 Technical Details (Optional)

**Analysis Method:**
- Cross-tabulation analysis
- Likert scale conversion (1-5)
- Percentage distributions
- Mean score comparisons
- Tier-wise segmentation

**Tools Used:**
- Python 3.13
- pandas (data analysis)
- matplotlib & seaborn (visualizations)
- openpyxl (Excel reading)

**Sample Size:**
- Total: 130 responses
- Tier-1: 103 responses
- Tier-2: 26 responses
- Tier-3: 1 response

---

**Last Updated:** November 2025
**Version:** 1.0
