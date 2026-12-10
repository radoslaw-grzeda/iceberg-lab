CREATE TABLE IF NOT EXISTS iceberg.lab.exchange_rates (
    date DATE,
    table_no VARCHAR,
    currency_code VARCHAR,
    currency_name VARCHAR,
    mid DECIMAL(10, 4),
    source_file VARCHAR,
    ingested_at TIMESTAMP(6) with time zone 
);