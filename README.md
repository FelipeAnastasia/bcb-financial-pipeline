# BCB Financial ETL Pipeline & SQL Analysis

An automated end-to-end ETL (Extract, Transform, Load) data pipeline built with Python and SQLite. The project extracts daily USD/BRL exchange rates from the Central Bank of Brazil (BCB) public API, cleans and transforms the raw JSON data, loads it into a relational database, and performs financial analysis using SQL.

## Architecture & Data Flow

```text
[BCB REST API] ──▶ [Extract (Python)] ──▶ [Transform (Pandas)] ──▶ [Load (SQLite)] ──▶ [SQL Analysis]
```

* **Extract (`src/extract.py`):** Fetches historical exchange rate data via HTTP GET requests using custom headers.
* **Transform (`src/transform.py`):** Converts string dates to `datetime64`, parses currency values to `float64`, and calculates daily percentage variations.
* **Load (`src/load.py`):** Persists the cleaned dataset into a local SQLite database (`data/finance.db`).
* **Analysis (`sql/analysis.sql`):** Queries the database to extract statistical summaries, positive variation days, and 7-day moving averages using SQL Window Functions.

## Tech Stack

* **Language:** Python 3
* **Data Manipulation:** Pandas, Requests
* **Database & Querying:** SQLite, SQL (Window Functions, Aggregations)

## Project Structure

```text
bcb-financial-pipeline/
├── assets/
│   └── sql_results.png
├── data/
│   └── finance.db
├── sql/
│   └── analysis.sql
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd bcb-financial-pipeline
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the ETL pipeline:
   ```bash
   python src/main.py
   ```

## SQL Analysis Preview

Below is a preview of the 7-day moving average calculation executed directly on the SQLite database:

![SQL Query Results](assets/sql_results.png)

### Key Insights from the Dataset
* **Highest Rate:** R$5.9708
* **Lowest Rate:** R$5.3346
* **Period Average:** R$5.62