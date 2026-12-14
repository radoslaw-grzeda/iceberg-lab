FROM apache/airflow:3.4.1
COPY pyproject.toml README.md /opt/iceberg-lab/
COPY src/ /opt/iceberg-lab/src/
RUN pip install --no-cache-dir /opt/iceberg-lab