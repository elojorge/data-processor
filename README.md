# Data Processor

Big data processing tool built with Python and Pandas for ETL operations.

## Features

- Data import from multiple sources
- Data transformation and cleaning
- Data aggregation and summarization
- Statistical analysis
- Data export to various formats
- Pipeline scheduling
- Error handling and logging
- Performance optimization

## Installation

```bash
git clone git@github.com:elojorge/data-processor.git
cd data-processor
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Supported Formats

- CSV
- Excel
- JSON
- Parquet
- SQL Databases

## API

```python
from data_processor import DataProcessor

processor = DataProcessor()
data = processor.load('data.csv')
cleaned = processor.clean(data)
result = processor.transform(cleaned)
processor.export(result, 'output.csv')
```

## Tech Stack

- Python 3.9+
- Pandas
- NumPy
- SQLAlchemy
- Apache Airflow (scheduling)

## License

MIT License
