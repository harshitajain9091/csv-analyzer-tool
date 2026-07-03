# csv-analyzer-tool
CSV Analyzer CLI Tool - Reads any CSV and generates 5 types of reports

markdown
# 📊 CSV Analyzer CLI Tool - Complete Edition

> A powerful Python tool that analyzes any CSV file and generates **5 different types of reports** automatically!

---

## 🎯 What Does This Tool Do?

This tool reads any CSV file and provides a complete analysis including:

| Feature | Description |
|---------|-------------|
| 📊 **Total Rows** | Count of all rows in the CSV file |
| 📋 **Column Names** | Lists all column headers |
| 🔢 **Data Types** | Automatically detects STRING, INTEGER, FLOAT, or DATE |
| 📈 **Top 5 Values** | Most frequent values per column with percentages |
| 📉 **Null Analysis** | Count of blank/null cells per column |
| 💯 **Data Completeness** | Overall data completeness percentage |

---

## ✨ Bonus Features

| Feature | Description | Output |
|---------|-------------|--------|
| 📊 **Excel Export** | Multi-sheet Excel report with summary and column-wise data | `.xlsx` |
| 🌐 **HTML Report** | Beautiful, responsive web-style report with cards & colors | `.html` |
| 📈 **Charts** | Visual bar charts for each column's top 5 values | `.png` |
| 📝 **Markdown Export** | Clean markdown format for documentation | `.md` |

---

## 📸 Sample Output

### 1. Command Line Output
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

text

### 2. HTML Report Preview

The HTML report includes:
- 📊 **Summary Cards** with key metrics (Total Rows, Columns, Null Cells, Completeness)
- 🎨 **Color-coded Data Types** (STRING, INTEGER, FLOAT, DATE)
- 📋 **Complete Analysis Table** with all columns
- 💻 **Responsive Design** that works on all devices
- 🎯 **Professional Styling** with hover effects

### 3. Excel Report

Multi-sheet Excel with:
- 📊 **Summary Sheet**: Overview of all columns
- 📋 **Individual Sheets**: Each column with top values and percentages
- 📈 **Formatted Data**: Clean and professional

### 4. Charts

Bar charts for each column showing:
- 📊 **Top 5 Values** with frequencies
- 🎨 **Color-coded bars**
- 📈 **Value labels** on each bar
- 📁 **PNG format** for easy sharing

---

## 🛠️ Installation

### Prerequisites
- Python 3.6 or higher

### Install Required Packages

```bash
pip install matplotlib openpyxl
Or Install All Packages
bash
pip install -r requirements.txt
requirements.txt
Create a requirements.txt file with:

text
matplotlib>=3.5.0
openpyxl>=3.1.0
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
Complete Example
bash
# Step 1: Run the tool
python csv_analyzer.py sample.csv

# Step 2: Check generated files
dir

# Output:
# report_20260702_195000.txt
# report_20260702_195000.md
# excel_report_20260702_195000.xlsx
# html_report_20260702_195000.html
# charts_20260702_195000/

Project Structure
csv-analyzer-tool/
│
├── 📄 csv_analyzer.py              # Main Python script
├── 📄 sample.csv                   # Sample data for testing
│
├── 📄 report_*.txt                 # Generated text report
├── 📄 report_*.md                  # Generated markdown report
├── 📊 excel_report_*.xlsx          # Generated Excel report
├── 🌐 html_report_*.html           # Generated HTML report
│
├── 📁 charts_*/                    # Generated charts folder
│   ├── chart_Name.png
│   ├── chart_Age.png
│   ├── chart_City.png
│   ├── chart_Salary.png
│   └── chart_JoinDate.png
│
├── 📄 README.md                    # Project documentation
└── 📄 requirements.txt             # Python dependencies
