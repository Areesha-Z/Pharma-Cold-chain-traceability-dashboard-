# Phase 3 run guide (all commands in the Ubuntu window)

## Once
    mkdir -p ~/phase3 && cd ~/phase3
    sudo apt install -y unzip && unzip /mnt/c/Users/YOUR_NAME/Downloads/phase3_pipeline.zip -d ~/phase3
    cp /mnt/c/Users/YOUR_NAME/Downloads/0[12347]_*.csv data/
    source ~/airflow-venv/bin/activate
    pip install duckdb psycopg2-binary
    sudo systemctl start postgresql
    sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'pharma';" -c "CREATE DATABASE pharma;"

## First load (most of the history)
    python generator.py 270000
    python pipeline.py load
    python pipeline.py publish

## Airflow
    mkdir -p ~/airflow/dags && cp dags/traceability_dag.py ~/airflow/dags/
    airflow standalone
Open http://localhost:8080 and switch on sdi_traceability_pipeline.

## The 2 refreshes (second Ubuntu window)
    cd ~/phase3 && source ~/airflow-venv/bin/activate
    python generator.py 10000      # wait for the DAG run, then Refresh in Power BI
    python generator.py 999999     # wait again, then Refresh again

## Start over
    rm -f warehouse.duckdb generator.offset landing/* processed/*
    sudo -u postgres psql -c "DROP DATABASE pharma;" -c "CREATE DATABASE pharma;"

## Grafana (PostgreSQL data source: localhost:5432, database pharma, TLS disabled)
Rows per micro-batch (bar chart):
    SELECT loadedat AS time, rowsloaded, latearrivals, mismatches FROM monitor_batch ORDER BY 1;
Average latency (seconds):
    SELECT loadedat AS time, avglatencysec FROM monitor_batch ORDER BY 1;
Set the dashboard time range to the last 24 hours.
