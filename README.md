# Analysis of User Application Data

A Python tool for comprehensive analysis of user application data, including statistical metrics, distribution analysis, and anomaly detection.

This project demonstrates practical data analysis skills for Information Security and Presales roles, showcasing ability to work with datasets and extract meaningful insights.

---

## Features

✔ **Statistical Analysis** – Calculate mean, median, standard deviation, quartiles  
✔ **Distribution Analysis** – Analyze data skewness, kurtosis, and categorical distributions  
✔ **Anomaly Detection** – Detect outliers using IQR or Z-score methods  
✔ **Pattern Recognition** – Find correlations and patterns in data  
✔ **Comprehensive Reports** – Generate JSON reports with findings  

---

## Requirements

- Python 3.7+
- pandas >= 1.3.0
- numpy >= 1.20.0

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/analysis-of-user-application-data.git
cd analysis-of-user-application-data
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the analyzer with:

```bash
python data_analyzer.py --file sample_data.csv
```

### Command Line Options

```bash
python data_analyzer.py --file <csv_file> [--method <method>] [--report <output_file>]
```

**Arguments:**
- `--file` – Path to CSV file (required)
- `--method` – Anomaly detection method: `iqr` (default) or `zscore`
- `--report` – Output JSON report file (default: `analysis_report.json`)

### Examples

Basic analysis with default settings:
```bash
python data_analyzer.py --file sample_data.csv
```

Using Z-score method for anomaly detection:
```bash
python data_analyzer.py --file sample_data.csv --method zscore
```

Save report to custom file:
```bash
python data_analyzer.py --file sample_data.csv --report my_report.json
```

## Example Output

```
=== Basic Statistics ===

Total Records: 30
Columns: application_id, status, processing_time_minutes, amount_usd, user_rating, resolution_days, retry_count

Missing Values:
(none)

processing_time_minutes:
  Mean: 28.43, Median: 20.00
  Std Dev: 110.45
  Min: 15.00, Max: 999.00
  Q1: 18.50, Q3: 22.50

=== Data Distribution Analysis ===

processing_time_minutes:
  Skewness: 8.3421
  Kurtosis: 68.2134
  IQR: 4.0000

status distribution:
  approved: 20 (66.67%)
  rejected: 6 (20.00%)
  pending: 4 (13.33%)

=== Anomaly Detection ===

processing_time_minutes: Found 1 anomalies (3.33%)
  Values: [999]

amount_usd: Found 1 anomalies (3.33%)
  Values: [10000]

retry_count: Found 1 anomalies (3.33%)
  Values: [10]

=== Pattern Analysis ===

High correlations found:
  processing_time_minutes <-> retry_count: 0.9245
  retry_count <-> resolution_days: 0.8934

✓ Report saved to analysis_report.json
✓ Analysis complete!
```

## Data Format

Input CSV should contain columns with numeric and categorical data. Example:

```csv
application_id,status,processing_time_minutes,amount_usd,user_rating
1,approved,15,500,5
2,rejected,45,300,2
```

## Analysis Methods

### Statistical Metrics
- Mean, median, standard deviation
- Min, max, quartiles (Q1, Q3)
- Variance

### Distribution Metrics
- Skewness (measure of asymmetry)
- Kurtosis (measure of tail heaviness)
- Interquartile Range (IQR)

### Anomaly Detection
- **IQR Method**: Detects values outside Q1 - 1.5×IQR and Q3 + 1.5×IQR
- **Z-Score Method**: Detects values beyond specified standard deviations (default: 3σ)

### Pattern Analysis
- Correlation matrix for numeric columns
- High correlation threshold: 0.7

## Project Structure

```
analysis-of-user-application-data/
├── data_analyzer.py       # Main analyzer script
├── sample_data.csv        # Example dataset
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .gitignore           # Git ignore rules
```

## Output Report

The analyzer generates a JSON report containing:
- Basic statistics for all numeric columns
- Detected anomalies with indices and percentages
- High correlations between variables
- Missing value analysis

Example `analysis_report.json`:
```json
{
  "statistics": {
    "total_records": 30,
    "columns": ["application_id", "status", ...],
    "processing_time_minutes_stats": {
      "mean": 28.43,
      "median": 20.0,
      "std": 110.45,
      ...
    }
  },
  "anomalies": {
    "processing_time_minutes": {
      "count": 1,
      "percentage": 3.33,
      "values": [999]
    }
  }
}
```

## Use Cases

- **Data Quality Assessment** – Identify data issues and inconsistencies
- **User Behavior Analysis** – Understand application patterns
- **Anomaly Detection** – Find unusual cases for investigation
- **Performance Monitoring** – Track metrics like processing time
- **Risk Assessment** – Identify applications with unusual characteristics

## License

MIT

## Author

Created as a project for entry-level Information Security and Presales roles.
