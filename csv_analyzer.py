#!/usr/bin/env python3
"""
CSV Analyzer CLI Tool - COMPLETE VERSION
Reads any CSV file and outputs:
- Clean summary with data types
- Top 5 frequent values
- Excel export
- HTML report
- Charts (optional)
"""

import csv
import sys
import os
from collections import Counter
from datetime import datetime

# Try to import optional packages
try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False

try:
    from openpyxl import Workbook
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False

def analyze_csv(filepath, output_format='txt'):
    """
    Main function to analyze CSV file and generate summary.
    """
    
    # Check if file exists
    if not os.path.exists(filepath):
        return f"❌ Error: File '{filepath}' not found.", None
    
    try:
        with open(filepath, 'r', encoding='utf-8-sig') as file:
            # Auto-detect delimiter
            sample = file.read(1024)
            file.seek(0)
            sniffer = csv.Sniffer()
            delimiter = sniffer.sniff(sample).delimiter
            
            reader = csv.DictReader(file, delimiter=delimiter)
            headers = reader.fieldnames
            
            if not headers:
                return "❌ Error: CSV file has no headers or is empty.", None
            
            rows = list(reader)
            total_rows = len(rows)
            
            if total_rows == 0:
                return generate_empty_report(headers, output_format), None
            
            # Analyze each column
            analysis = {}
            
            for col in headers:
                col_data = [row.get(col, '').strip() for row in rows]
                null_count = sum(1 for val in col_data if val == '')
                non_null = [val for val in col_data if val != '']
                
                # Data type detection
                if not non_null:
                    data_type = "NULL (all empty)"
                else:
                    sample_values = non_null[:10]
                    if all(is_float(v) for v in sample_values):
                        data_type = "FLOAT/NUMBER"
                    elif all(v.isdigit() for v in sample_values):
                        data_type = "INTEGER"
                    elif all(is_date(v) for v in sample_values):
                        data_type = "DATE"
                    else:
                        data_type = "STRING"
                
                # Top 5 frequent values
                if non_null:
                    freq_counter = Counter(non_null)
                    top_5 = freq_counter.most_common(5)
                else:
                    top_5 = []
                
                analysis[col] = {
                    'data_type': data_type,
                    'null_count': null_count,
                    'total_rows': total_rows,
                    'top_5': top_5,
                    'unique_count': len(set(non_null))
                }
            
            # Generate all reports
            report = generate_report(filepath, headers, total_rows, analysis, output_format)
            
            # === BONUS 1: Excel Export ===
            if HAS_OPENPYXL:
                export_to_excel(filepath, analysis, headers, total_rows)
            
            # === BONUS 2: HTML Report ===
            generate_html_report(filepath, headers, total_rows, analysis)
            
            # === BONUS 3: Charts ===
            if HAS_MATPLOTLIB:
                generate_charts(analysis, headers)
            
            return report, analysis
            
    except Exception as e:
        return f"❌ Error reading CSV: {str(e)}", None

def is_float(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

def is_date(value):
    date_formats = ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y/%m/%d']
    for fmt in date_formats:
        try:
            datetime.strptime(value, fmt)
            return True
        except (ValueError, TypeError):
            continue
    return False

def generate_empty_report(headers, output_format):
    report = []
    if output_format == 'md':
        report.append("# 📊 CSV Analysis Report\n")
    else:
        report.append("=" * 60)
        report.append("📊 CSV ANALYSIS REPORT")
        report.append("=" * 60)
    
    report.append(f"\n📁 File: CSV file")
    report.append(f"📅 Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"\n📊 Total Rows: 0 (empty file)")
    report.append(f"📋 Columns: {', '.join(headers)}")
    report.append("\n⚠️ This CSV file has headers but no data rows.")
    
    return '\n'.join(report)

def generate_report(filepath, headers, total_rows, analysis, output_format):
    report = []
    
    # Header
    if output_format == 'md':
        report.append("# 📊 CSV Analysis Report\n")
    else:
        report.append("=" * 60)
        report.append("📊 CSV ANALYSIS REPORT")
        report.append("=" * 60)
    
    report.append(f"\n📁 File: {filepath}")
    report.append(f"📅 Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"\n📊 Total Rows: {total_rows}")
    report.append(f"📋 Total Columns: {len(headers)}")
    report.append(f"📌 Column Names: {', '.join(headers)}")
    
    # Column Details
    if output_format == 'md':
        report.append("\n## 📋 Column Analysis\n")
    else:
        report.append("\n" + "=" * 60)
        report.append("📋 COLUMN ANALYSIS")
        report.append("=" * 60)
    
    for col, data in analysis.items():
        if output_format == 'md':
            report.append(f"\n### `{col}`")
        else:
            report.append(f"\n► Column: {col}")
            report.append(f"  ──────────────────")
        
        report.append(f"  • Data Type: {data['data_type']}")
        report.append(f"  • Null/Blank Count: {data['null_count']} / {data['total_rows']} ({data['null_count']/data['total_rows']*100:.1f}%)")
        report.append(f"  • Unique Values: {data['unique_count']}")
        
        if data['top_5']:
            if output_format == 'md':
                report.append("  • Top 5 Most Frequent Values:")
                for val, count in data['top_5']:
                    pct = (count / data['total_rows']) * 100
                    report.append(f"    - `{val}` → {count} times ({pct:.1f}%)")
            else:
                report.append(f"  • Top 5 Most Frequent Values:")
                for val, count in data['top_5']:
                    pct = (count / data['total_rows']) * 100
                    report.append(f"    → {val} ({count} times, {pct:.1f}%)")
        else:
            report.append("  • No non-null values found")
    
    # Summary Stats
    if output_format == 'md':
        report.append("\n## 📈 Summary Statistics\n")
    else:
        report.append("\n" + "=" * 60)
        report.append("📈 SUMMARY STATISTICS")
        report.append("=" * 60)
    
    report.append(f"  • Total Cells: {total_rows * len(headers)}")
    total_nulls = sum(data['null_count'] for data in analysis.values())
    report.append(f"  • Total Null/Blank Cells: {total_nulls}")
    if total_rows > 0:
        report.append(f"  • Data Completeness: {(1 - total_nulls/(total_rows*len(headers)))*100:.1f}%")
    
    if output_format == 'md':
        report.append("\n---")
        report.append(f"\n*Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
    else:
        report.append("\n" + "=" * 60)
        report.append(f"Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return '\n'.join(report)

# ==================== BONUS 1: EXCEL EXPORT ====================

def export_to_excel(filepath, analysis, headers, total_rows):
    """Export analysis to Excel file."""
    if not HAS_OPENPYXL:
        print("⚠️ OpenPyXL not installed. Skipping Excel export.")
        return
    
    try:
        wb = Workbook()
        
        # Summary sheet
        ws = wb.active
        ws.title = "Summary"
        ws.append(['CSV Analysis Report'])
        ws.append(['File:', filepath])
        ws.append(['Generated:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
        ws.append(['Total Rows:', total_rows])
        ws.append([])
        ws.append(['Column', 'Data Type', 'Null Count', 'Unique Values'])
        
        for col, data in analysis.items():
            ws.append([col, data['data_type'], data['null_count'], data['unique_count']])
        
        # Individual column sheets
        for col, data in analysis.items():
            sheet_name = col[:31]  # Excel limit 31 chars
            ws_col = wb.create_sheet(title=sheet_name)
            ws_col.append(['Value', 'Frequency', 'Percentage'])
            total = data['total_rows']
            for val, count in data['top_5']:
                pct = (count/total)*100 if total > 0 else 0
                ws_col.append([val, count, f'{pct:.1f}%'])
        
        # Save
        filename = f"excel_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        wb.save(filename)
        print(f"✅ Excel report saved to: {filename}")
        
    except Exception as e:
        print(f"⚠️ Could not create Excel: {e}")

# ==================== BONUS 2: HTML REPORT ====================

def generate_html_report(filepath, headers, total_rows, analysis):
    """Generate beautiful HTML report."""
    try:
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>CSV Analysis Report</title>
    <style>
        body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
        h2 {{ color: #34495e; margin-top: 30px; }}
        .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0; }}
        .stat-box {{ background: #ecf0f1; padding: 15px; border-radius: 8px; text-align: center; }}
        .stat-box .number {{ font-size: 28px; font-weight: bold; color: #2c3e50; }}
        .stat-box .label {{ color: #7f8c8d; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th {{ background: #3498db; color: white; padding: 12px; text-align: left; }}
        td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
        tr:hover {{ background: #f8f9fa; }}
        .badge {{ display: inline-block; padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: bold; }}
        .badge-string {{ background: #3498db; color: white; }}
        .badge-integer {{ background: #2ecc71; color: white; }}
        .badge-float {{ background: #e67e22; color: white; }}
        .badge-date {{ background: #9b59b6; color: white; }}
        .badge-null {{ background: #e74c3c; color: white; }}
        .footer {{ text-align: center; margin-top: 40px; color: #95a5a6; font-size: 14px; border-top: 1px solid #ecf0f1; padding-top: 20px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 CSV Analysis Report</h1>
        <p><strong>File:</strong> {filepath}</p>
        <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        
        <div class="stats">
            <div class="stat-box">
                <div class="number">{total_rows}</div>
                <div class="label">Total Rows</div>
            </div>
            <div class="stat-box">
                <div class="number">{len(headers)}</div>
                <div class="label">Total Columns</div>
            </div>
            <div class="stat-box">
                <div class="number">{sum(data['null_count'] for data in analysis.values())}</div>
                <div class="label">Total Null Cells</div>
            </div>
            <div class="stat-box">
                <div class="number">{100 - (sum(data['null_count'] for data in analysis.values())/(total_rows*len(headers))*100 if total_rows > 0 else 0):.1f}%</div>
                <div class="label">Data Completeness</div>
            </div>
        </div>
        
        <h2>📋 Column Analysis</h2>
        <table>
            <tr>
                <th>Column</th>
                <th>Data Type</th>
                <th>Null Count</th>
                <th>Unique Values</th>
                <th>Top 5 Values</th>
            </tr>
"""
        
        badge_classes = {
            'STRING': 'badge-string',
            'INTEGER': 'badge-integer',
            'FLOAT/NUMBER': 'badge-float',
            'DATE': 'badge-date',
            'NULL (all empty)': 'badge-null'
        }
        
        for col, data in analysis.items():
            badge_class = badge_classes.get(data['data_type'], 'badge-string')
            top_values = ', '.join([f"{v} ({c})" for v, c in data['top_5']])
            if not top_values:
                top_values = 'No values'
            
            html += f"""
            <tr>
                <td><strong>{col}</strong></td>
                <td><span class="badge {badge_class}">{data['data_type']}</span></td>
                <td>{data['null_count']} / {data['total_rows']}</td>
                <td>{data['unique_count']}</td>
                <td>{top_values}</td>
            </tr>
"""
        
        html += f"""
        </table>
        <div class="footer">
            <p>Report generated by CSV Analyzer Tool</p>
            <p>© {datetime.now().year} All Rights Reserved</p>
        </div>
    </div>
</body>
</html>
"""
        
        filename = f"html_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"✅ HTML report saved to: {filename}")
        
    except Exception as e:
        print(f"⚠️ Could not create HTML: {e}")

# ==================== BONUS 3: CHARTS ====================

def generate_charts(analysis, headers):
    """Generate bar charts for each column."""
    if not HAS_MATPLOTLIB:
        print("⚠️ Matplotlib not installed. Skipping charts.")
        return
    
    try:
        # Create charts folder
        charts_dir = f"charts_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        os.makedirs(charts_dir, exist_ok=True)
        
        chart_count = 0
        for col, data in analysis.items():
            if data['top_5']:
                values = [str(val) for val, count in data['top_5']]
                counts = [count for val, count in data['top_5']]
                
                plt.figure(figsize=(10, 6))
                bars = plt.bar(values, counts, color='#3498db', edgecolor='black', linewidth=1)
                
                # Add value labels on bars
                for bar, count in zip(bars, counts):
                    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                            str(count), ha='center', va='bottom', fontweight='bold')
                
                plt.title(f'Top 5 Values: {col}', fontsize=14, fontweight='bold')
                plt.xlabel(col, fontsize=12)
                plt.ylabel('Frequency', fontsize=12)
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                
                # Save chart
                chart_file = f"{charts_dir}/chart_{col.replace(' ', '_').replace('/', '_')}.png"
                plt.savefig(chart_file, dpi=100)
                plt.close()
                chart_count += 1
        
        if chart_count > 0:
            print(f"✅ {chart_count} charts saved in: {charts_dir}/")
        else:
            print("ℹ️ No charts generated (no data with top 5 values)")
            
    except Exception as e:
        print(f"⚠️ Could not generate charts: {e}")

# ==================== MAIN ====================

def main():
    """CLI Entry Point."""
    if len(sys.argv) < 2:
        print("❌ Usage: python csv_analyzer.py <csv_file_path> [txt|md]")
        print("   Example: python csv_analyzer.py data.csv")
        print("   Example: python csv_analyzer.py data.csv md")
        print("\n📦 Bonus Features (Auto-generated):")
        print("   ✅ Excel export (.xlsx)")
        print("   ✅ HTML report (.html)")
        print("   ✅ Charts (.png) - if matplotlib installed")
        sys.exit(1)
    
    filepath = sys.argv[1]
    output_format = sys.argv[2].lower() if len(sys.argv) > 2 else 'txt'
    
    if output_format not in ['txt', 'md']:
        print("⚠️ Invalid format. Using 'txt' as default.")
        output_format = 'txt'
    
    print("\n🚀 CSV Analyzer Starting...")
    print("=" * 50)
    
    # Run analysis
    result, analysis = analyze_csv(filepath, output_format)
    
    # Print result
    print(result)
    
    # Save main report
    if output_format == 'md':
        output_file = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    else:
        output_file = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result)
    print(f"\n✅ Main report saved to: {output_file}")
    
    print("\n" + "=" * 50)
    print("✨ Analysis Complete! All reports generated.")
    print("📁 Check your folder for:")
    print("   📄 Main report (.txt or .md)")
    print("   📊 Excel report (.xlsx) - if openpyxl installed")
    print("   🌐 HTML report (.html)")
    print("   📈 Charts folder - if matplotlib installed")

if __name__ == "__main__":
    main()