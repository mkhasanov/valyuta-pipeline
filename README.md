# Valyuta Pipeline 🇺🇿

An automated data pipeline that collects USD exchange rates 
from NBU (Central Bank of Uzbekistan), transforms and visualizes the data.

## Architecture

## Tech Stack

- **Python** — data collection
- **PostgreSQL** — storage
- **Apache Airflow** — daily scheduling
- **dbt** — transformation & testing
- **Metabase** — dashboard
- **Docker** — containerization

## How it works

1. Airflow triggers daily to fetch USD rate from NBU API
2. Saves raw data to PostgreSQL
3. dbt calculates weekly average, highest and lowest rates
4. Metabase displays results on a dashboard

## Getting Started

```bash
# Start Airflow
cd airflow
docker-compose up -d

# Run dbt
cd valyuta_project
dbt run
dbt test
```
