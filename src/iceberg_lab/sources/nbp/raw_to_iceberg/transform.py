from iceberg_lab.sources.nbp.raw_to_iceberg.models import NBPExchangeRates
import json
import datetime
import pyarrow as pa
from iceberg_lab.sources.nbp.raw_to_iceberg.errors import TransformRawDataError
import logging

logger = logging.getLogger(__name__)

ARROW_SCHEMA = pa.schema([
    ("date", pa.date32()),
    ('table_no', pa.string()),
    ('currency_code', pa.string()),
    ('currency_name', pa.string()),
    ('mid', pa.decimal128(22, 10)),
    ('source_file', pa.string()),
    ('ingested_at', pa.timestamp('us', tz='UTC')),
])


def _example_data_for_tests(path: str) -> dict:
    ''' Seed data from file.
    Args:
        path: Path to file
    Returns:
        dict: Dictionary of data
    '''
    with open(path, 'r', encoding='utf-8') as file:
        file = json.load(file)
        return file


def transform(raw_data: list[dict], source_file: str) -> pa.Table:
    ''' Transform raw data to list of ExchangeRates.

    Args:
        raw_data: Raw data from S3 bucket
        source_file: Source file name
    Returns:
        pa.Table: Table of ExchangeRates
    Throws:
        TransformRawDataError: If error transforming raw data
    '''
    
    exchange_rates: list[dict] = []
    ingested_at = datetime.datetime.now(datetime.timezone.utc)
    try:
        for item in raw_data:
            for rate in item['rates']:
                exchange_rates.append(NBPExchangeRates(
                    date=item['effectiveDate'],
                    table_no=item['no'],
                    currency_code=rate['code'],
                    currency_name=rate['currency'],
                    mid=rate['mid'],
                    source_file=source_file,
                    ingested_at=ingested_at
                ).model_dump())
    except Exception as e:
        raise TransformRawDataError(f"Error transforming raw data: {e}") from e
    logger.info(f'Transformed raw data to {len(exchange_rates)} exchange rates')
    return pa.Table.from_pylist(exchange_rates, schema=ARROW_SCHEMA)