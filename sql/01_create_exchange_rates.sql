CREATE TABLE IF NOT EXISTS lab.exchange_rates (
    date DATE,
    table_no VARCHAR,
    currency_code VARCHAR,
    currency_name VARCHAR,
    mid DECIMAL(22, 10),
    source_file VARCHAR,
    ingested_at TIMESTAMP(6) with time zone 
);