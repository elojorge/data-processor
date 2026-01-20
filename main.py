import pandas as pd
import numpy as np
from pathlib import Path

class DataProcessor:
    def __init__(self):
        self.data = None
        self.original_data = None
    
    def load(self, filepath):
        """Load data from file"""
        filepath = Path(filepath)
        if filepath.suffix == '.csv':
            self.data = pd.read_csv(filepath)
        elif filepath.suffix in ['.xls', '.xlsx']:
            self.data = pd.read_excel(filepath)
        elif filepath.suffix == '.json':
            self.data = pd.read_json(filepath)
        elif filepath.suffix == '.parquet':
            self.data = pd.read_parquet(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath.suffix}")
        
        self.original_data = self.data.copy()
        return self.data
    
    def clean(self, data=None):
        """Clean data - handle missing values, duplicates"""
        if data is None:
            data = self.data
        
        # Remove duplicates
        data = data.drop_duplicates()
        
        # Fill missing values
        data = data.fillna(data.mean(numeric_only=True))
        
        self.data = data
        return data
    
    def transform(self, data=None):
        """Transform data - normalization, encoding, etc"""
        if data is None:
            data = self.data
        
        # Simple normalization for numeric columns
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            max_val = data[col].max()
            min_val = data[col].min()
            if max_val - min_val != 0:
                data[col] = (data[col] - min_val) / (max_val - min_val)
        
        self.data = data
        return data
    
    def aggregate(self, group_by, agg_dict):
        """Aggregate data by group"""
        return self.data.groupby(group_by).agg(agg_dict)
    
    def filter(self, condition):
        """Filter data by condition"""
        return self.data[condition]
    
    def export(self, data=None, filepath='output.csv'):
        """Export data to file"""
        if data is None:
            data = self.data
        
        filepath = Path(filepath)
        if filepath.suffix == '.csv':
            data.to_csv(filepath, index=False)
        elif filepath.suffix in ['.xls', '.xlsx']:
            data.to_excel(filepath, index=False)
        elif filepath.suffix == '.json':
            data.to_json(filepath)
        elif filepath.suffix == '.parquet':
            data.to_parquet(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath.suffix}")
    
    def get_summary(self):
        """Get data summary statistics"""
        return {
            'shape': self.data.shape,
            'columns': self.data.columns.tolist(),
            'dtypes': self.data.dtypes.to_dict(),
            'missing': self.data.isnull().sum().to_dict()
        }

def main():
    processor = DataProcessor()
    print("Data Processor ready")

if __name__ == '__main__':
    main()
