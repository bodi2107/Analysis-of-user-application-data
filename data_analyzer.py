import pandas as pd
import numpy as np
from collections import Counter
import json


class ApplicationDataAnalyzer:
    """Analyzer for user application data"""

    def __init__(self, csv_file_path):
        """
        Initialize analyzer with CSV file
        
        Args:
            csv_file_path: Path to CSV file with application data
        """
        self.df = pd.read_csv(csv_file_path)
        self.statistics = {}
        self.anomalies = {}

    def calculate_basic_statistics(self):
        """Calculate basic statistical metrics"""
        print("\n=== Basic Statistics ===\n")
        
        stats = {
            "total_records": len(self.df),
            "columns": list(self.df.columns),
            "missing_values": self.df.isnull().sum().to_dict(),
            "data_types": self.df.dtypes.astype(str).to_dict()
        }
        
        # Numeric columns statistics
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            stats[f"{col}_stats"] = {
                "mean": float(self.df[col].mean()),
                "median": float(self.df[col].median()),
                "std": float(self.df[col].std()),
                "min": float(self.df[col].min()),
                "max": float(self.df[col].max()),
                "q25": float(self.df[col].quantile(0.25)),
                "q75": float(self.df[col].quantile(0.75))
            }
            
        self.statistics = stats
        self._print_stats(stats)
        
        return stats

    def analyze_distribution(self):
        """Analyze data distribution"""
        print("\n=== Data Distribution Analysis ===\n")
        
        distribution = {}
        
        # Numeric columns distribution
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            q1 = self.df[col].quantile(0.25)
            q3 = self.df[col].quantile(0.75)
            iqr = q3 - q1
            
            distribution[f"{col}_distribution"] = {
                "skewness": float(self.df[col].skew()),
                "kurtosis": float(self.df[col].kurtosis()),
                "iqr": float(iqr),
                "variance": float(self.df[col].var())
            }
            
            print(f"{col}:")
            print(f"  Skewness: {self.df[col].skew():.4f}")
            print(f"  Kurtosis: {self.df[col].kurtosis():.4f}")
            print(f"  IQR: {iqr:.4f}\n")
        
        # Categorical columns distribution
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            value_counts = self.df[col].value_counts()
            distribution[f"{col}_categories"] = value_counts.to_dict()
            
            print(f"{col} distribution:")
            for value, count in value_counts.items():
                percentage = (count / len(self.df)) * 100
                print(f"  {value}: {count} ({percentage:.2f}%)")
            print()
        
        return distribution

    def detect_anomalies(self, numeric_method='iqr', std_threshold=3):
        """
        Detect anomalies in numeric data
        
        Args:
            numeric_method: 'iqr' or 'zscore' for anomaly detection
            std_threshold: Number of standard deviations for z-score method
        """
        print("\n=== Anomaly Detection ===\n")
        
        anomalies = {}
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        
        for col in numeric_cols:
            if numeric_method == 'iqr':
                q1 = self.df[col].quantile(0.25)
                q3 = self.df[col].quantile(0.75)
                iqr = q3 - q1
                lower_bound = q1 - 1.5 * iqr
                upper_bound = q3 + 1.5 * iqr
                
                outliers = self.df[(self.df[col] < lower_bound) | (self.df[col] > upper_bound)]
                
            else:  # zscore method
                z_scores = np.abs((self.df[col] - self.df[col].mean()) / self.df[col].std())
                outliers = self.df[z_scores > std_threshold]
            
            if len(outliers) > 0:
                anomalies[col] = {
                    "count": len(outliers),
                    "percentage": (len(outliers) / len(self.df)) * 100,
                    "values": outliers[col].tolist()
                }
                
                print(f"{col}: Found {len(outliers)} anomalies ({(len(outliers) / len(self.df)) * 100:.2f}%)")
                print(f"  Values: {outliers[col].tolist()}\n")
            else:
                print(f"{col}: No anomalies detected\n")
        
        self.anomalies = anomalies
        return anomalies

    def find_patterns(self):
        """Find patterns in data"""
        print("\n=== Pattern Analysis ===\n")
        
        patterns = {}
        
        # Correlation analysis for numeric columns
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 1:
            corr_matrix = self.df[numeric_cols].corr()
            high_corr = []
            
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    corr_value = corr_matrix.iloc[i, j]
                    if abs(corr_value) > 0.7:
                        high_corr.append({
                            "columns": f"{corr_matrix.columns[i]} <-> {corr_matrix.columns[j]}",
                            "correlation": float(corr_value)
                        })
            
            if high_corr:
                patterns["high_correlations"] = high_corr
                print("High correlations found:")
                for corr in high_corr:
                    print(f"  {corr['columns']}: {corr['correlation']:.4f}")
                print()
        
        return patterns

    def _print_stats(self, stats):
        """Print statistics in readable format"""
        print(f"Total Records: {stats['total_records']}")
        print(f"Columns: {', '.join(stats['columns'])}")
        print(f"\nMissing Values:")
        for col, count in stats['missing_values'].items():
            if count > 0:
                print(f"  {col}: {count}")
        print()
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if f"{col}_stats" in stats:
                s = stats[f"{col}_stats"]
                print(f"{col}:")
                print(f"  Mean: {s['mean']:.2f}, Median: {s['median']:.2f}")
                print(f"  Std Dev: {s['std']:.2f}")
                print(f"  Min: {s['min']:.2f}, Max: {s['max']:.2f}")
                print(f"  Q1: {s['q25']:.2f}, Q3: {s['q75']:.2f}\n")

    def generate_report(self, output_file='analysis_report.json'):
        """Generate comprehensive analysis report"""
        report = {
            "statistics": self.statistics,
            "anomalies": self.anomalies,
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"\n✓ Report saved to {output_file}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="User Application Data Analyzer"
    )
    
    parser.add_argument(
        "--file",
        required=True,
        help="Path to CSV file with application data"
    )
    
    parser.add_argument(
        "--method",
        default='iqr',
        choices=['iqr', 'zscore'],
        help="Anomaly detection method (default: iqr)"
    )
    
    parser.add_argument(
        "--report",
        default='analysis_report.json',
        help="Output report file (default: analysis_report.json)"
    )
    
    args = parser.parse_args()
    
    try:
        analyzer = ApplicationDataAnalyzer(args.file)
        
        analyzer.calculate_basic_statistics()
        analyzer.analyze_distribution()
        analyzer.detect_anomalies(numeric_method=args.method)
        analyzer.find_patterns()
        analyzer.generate_report(args.report)
        
        print("\n✓ Analysis complete!")
        
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
