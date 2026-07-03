# csv-analyzer-tool
CSV Analyzer CLI Tool - Reads any CSV and generates 5 types of reports

markdown
# CSV Analyzer CLI Tool

> A Python tool that reads any CSV file and generates complete analysis reports with 5 different output formats.

---

## 🎯 What Does This Tool Do?

This tool reads any CSV file and provides:

- ✅ Total rows and column names
- ✅ Automatic data type detection (STRING, INTEGER, FLOAT, DATE)
- ✅ Top 5 most frequent values per column with percentages
- ✅ Null/blank cell count with percentages
- ✅ Data completeness percentage

---

## ✨ Bonus Features

| Feature | Output |
|---------|--------|
| Excel Export | `.xlsx` file with multiple sheets |
| HTML Report | `.html` file with beautiful styling |
| Charts | `.png` bar charts for each column |
| Markdown Export | `.md` file for documentation |

---

## 🛠️ Installation

### Prerequisites
- Python 3.6 or higher

### Install Required Packages

```bash
pip install matplotlib openpyxl
📝 Usage
Basic Usage (TXT Output)
bash
python csv_analyzer.py sample.csv
Markdown Output
bash
python csv_analyzer.py sample.csv md
With Your Own CSV
bash
python csv_analyzer.py your_file.csv
📸 Sample Output
text
============================================================
📊 CSV ANALYSIS REPORT
============================================================

📁 File: sample.csv
📅 Generated: 2026-07-02 19:50:00

📊 Total Rows: 10
📋 Total Columns: 5
📌 Column Names: Name, Age, City, Salary, JoinDate

============================================================
📋 COLUMN ANALYSIS
============================================================

► Column: Name
  ──────────────────
  • Data Type: STRING
  • Null/Blank Count: 0 / 10 (0.0%)
  • Unique Values: 10
  • Top 5 Most Frequent Values:
    → Alice (1 times, 10.0%)
    → Bob (1 times, 10.0%)
    → Charlie (1 times, 10.0%)
    → Diana (1 times, 10.0%)
    → Eve (1 times, 10.0%)

► Column: Age
  ──────────────────
  • Data Type: INTEGER
  • Null/Blank Count: 0 / 10 (0.0%)
  • Unique Values: 10
  • Top 5 Most Frequent Values:
    → 30 (1 times, 10.0%)
    → 25 (1 times, 10.0%)
    → 35 (1 times, 10.0%)
    → 28 (1 times, 10.0%)
    → 32 (1 times, 10.0%)

► Column: City
  ──────────────────
  • Data Type: STRING
  • Null/Blank Count: 0 / 10 (0.0%)
  • Unique Values: 5
  • Top 5 Most Frequent Values:
    → New York (3 times, 30.0%)
    → Los Angeles (2 times, 20.0%)
    → Chicago (2 times, 20.0%)
    → San Francisco (2 times, 20.0%)
    → Boston (1 times, 10.0%)

► Column: Salary
  ──────────────────
  • Data Type: INTEGER
  • Null/Blank Count: 0 / 10 (0.0%)
  • Unique Values: 10
  • Top 5 Most Frequent Values:
    → 75000 (1 times, 10.0%)
    → 68000 (1 times, 10.0%)
    → 82000 (1 times, 10.0%)
    → 71000 (1 times, 10.0%)
    → 90000 (1 times, 10.0%)

► Column: JoinDate
  ──────────────────
  • Data Type: DATE
  • Null/Blank Count: 0 / 10 (0.0%)
  • Unique Values: 10
  • Top 5 Most Frequent Values:
    → 2020-01-15 (1 times, 10.0%)
    → 2021-03-20 (1 times, 10.0%)
    → 2019-07-10 (1 times, 10.0%)
    → 2022-02-01 (1 times, 10.0%)
    → 2020-11-05 (1 times, 10.0%)

============================================================
📈 SUMMARY STATISTICS
============================================================
  • Total Cells: 50
  • Total Null/Blank Cells: 0
  • Data Completeness: 100.0%

============================================================
Report generated on 2026-07-02 19:50:00
📂 Output Files
File	Description
report_*.txt	Main summary report
report_*.md	Markdown report
excel_report_*.xlsx	Excel report
html_report_*.html	HTML report
charts_*/chart_*.png	Bar charts
🛡️ Edge Cases Handled
Scenario	Behavior
Missing file	"Error: File not found"
Empty CSV	Graceful handling
All-null column	"NULL (all empty)"
Different delimiters	Auto-detected
Special characters	UTF-8 support
📁 Project Structure
text
csv-analyzer-tool/
├── csv_analyzer.py          # Main code
├── sample.csv               # Sample data
├── report_*.txt             # Text report
├── report_*.md              # Markdown report
├── excel_report_*.xlsx      # Excel report
├── html_report_*.html       # HTML report
├── charts_*/                # Charts folder
├── README.md                # Documentation
└── requirements.txt         # Dependencies
🔧 requirements.txt
text
matplotlib>=3.5.0
openpyxl>=3.1.0
✅ All Requirements Met
Requirement	Status
CLI Tool	✅
Read CSV	✅
Total Rows	✅
Column Names	✅
Data Types	✅
Top 5 Values	✅
Null Count	✅
Edge Cases	✅
TXT/MD Export	✅
Excel Export	✅
HTML Report	✅
Charts	✅

