# ICEBERG-LAB
First time with Apache Iceberg exploration.
Bigger projects that I'm think, I just explore how the Iceberg works, and prepare some pipeline to load the data into the Iceberg.

## Project Steps:
1. At the first I configure the all services, set up them, connect and run. Make sure they are working and connected.
2. Then I start working with the Trino, prepare the some tables in Iceberg format, run some queries, 
tested them, looked how the Iceberg works, how and what kind of the data they needed they created.
3. Then I want to check how it's worked when the files are already exists in the S3 bucket, and I found the problem that we should on this files create also a tables with the Iceberg format.
4. So I create a pipeline, I use the NbpRates for the example, and this pipeline:

### Part 1: raw ingestion
- Extract the data from the NbpRates API
- Checks that the data format is correct
- load it into the S3 bucket in raw folder for specific date (If we have 2 files for the same date, we create both of files because the timestamp is different and we want to measure all the operations)
![alt text](images/nbp_rates_api_extract.png)
![alt text](images/raw_data_in_s3.png)

### Part 2: Iceberg table
- Define the table schema and the data types
- Create a table in Iceberg format
- Extract the last file for the specific date from the S3 raw bucket
- Transform the data with the defined schema and types, validate it
- Overwrite the data in the S3 bucket in Iceberg folder, overwrite the data with the same operation date.
![alt text](images/nbp_rates_iceberg_table_1.png)
![alt text](images/nbp_rates_iceberg_table_2.png)
