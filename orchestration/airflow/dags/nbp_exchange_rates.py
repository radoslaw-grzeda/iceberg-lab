from datetime import datetime, date
from airflow.sdk import dag, task
import pendulum
import logging
import json
from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.api_to_raw.errors import  NbpApiDataNotFoundError, NbpApiError, S3ObjectCreationError
from iceberg_lab.sources.nbp.raw_to_iceberg.errors import NoDataFoundInS3Error, LoadDataToIcebergError
from iceberg_lab.sources.nbp.api_to_raw.load_to_s3 import put_object_to_s3
from iceberg_lab.sources.nbp.api_to_raw.extract import extract_nbp_data
from iceberg_lab.sources.nbp.raw_to_iceberg.extract import extract_from_s3
from iceberg_lab.sources.nbp.raw_to_iceberg.transform import transform
from iceberg_lab.sources.nbp.raw_to_iceberg.load import build_catalog, load_data_to_iceberg
from iceberg_lab.sources.nbp.api_to_raw.config import NbpConfig

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)


@dag(
    dag_id="nbp_exchange_rates",
    start_date=pendulum.datetime(2026, 1, 1, tz="Europe/Warsaw"),
    catchup=False,
    schedule="0 18 * * *",
    tags=["nbp", "exchange_rates"],
    default_args={
        'retries': 2,
        'retry_delay': pendulum.duration(minutes=5),
    }
)
def nbp_exchange_rates_dag():
    

    @task(task_id="extract_and_load_raw_data")
    def extract_and_load_raw_data(ds: str | None = None):
        try:
            s3_config = S3Config()
            nbp_config = NbpConfig(table_date=ds)

            data = extract_nbp_data(nbp_config)
            body = json.dumps(data).encode('utf-8')
            key: str = put_object_to_s3(body, s3_config, nbp_config.resolved_date)
            logger.info(f'NBP data extracted and put to S3: {key}')
            return key
        except NbpApiDataNotFoundError as e:
            logger.warning(f'NBP API data not found: {e}')
            raise NbpApiDataNotFoundError(f'NBP API data not found: {e}')
        except (NbpApiError, S3ObjectCreationError) as e:
            logger.error(f'Pipeline failed: {e}')
            raise S3ObjectCreationError(f'Pipeline failed: {e}')
    
    @task(task_id="transform_and_create_iceberg_table")
    def transform_and_create_iceberg_table(ds: str | None = None):
        try:
            s3_config = S3Config()
            nbp_config = NbpConfig(table_date=ds)
            catalog = build_catalog(s3_config)

            file_name, raw_data, date_when = extract_from_s3(s3_config, nbp_config.resolved_date)
            transformed_data = transform(raw_data, file_name)
            load_data_to_iceberg(catalog, s3_config.iceberg_table_name, transformed_data, date_when)
        except NoDataFoundInS3Error as e: 
            logger.error(f'Pipeline failed: {e}')
            raise NoDataFoundInS3Error(f'Pipeline failed: {e}')
        except LoadDataToIcebergError as e:
            logger.error(f'Pipeline failed: {e}')
            raise LoadDataToIcebergError(f'Pipeline failed: {e}')
        except Exception as e:
            logger.error(f'Pipeline failed: {e}')
            raise Exception(f'Pipeline failed: {e}')
    
    extract_and_load_raw_data() >> transform_and_create_iceberg_table()

nbp_exchange_rates_dag()