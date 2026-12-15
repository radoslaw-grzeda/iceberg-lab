from datetime import datetime
from pyiceberg.catalog import load_catalog, Catalog
from pyiceberg.expressions import EqualTo
from datetime import date
from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.raw_to_iceberg.errors import BuildCatalogError, LoadDataToIcebergError
import pyarrow as pa
import logging

logger = logging.getLogger(__name__)

def build_catalog(config: S3Config) -> Catalog:
    ''' Build rest catalog for Iceberg.

    Args:
        config: Config
    Returns:
        Iceberg Catalog
    Throws:
        BuildCatalogError: If error building catalog
    '''
    try:
        return load_catalog(
            "lab",
            type="rest",
            uri=config.iceberg_rest_endpoint_url,
            **{
                "s3.endpoint": config.endpoint_url,
                "s3.access-key-id": config.access_key_id,
                "s3.secret-access-key": config.secret_access_key,
                "s3.path-style-access": "true",
                "s3.region": config.region_name
            },
        )
    except Exception as e:
        raise BuildCatalogError(f"Error building catalog: {e}")

def load_data_to_iceberg(catalog: Catalog, table_name: str, data: pa.Table, effective_date: date) -> None:
    ''' Method responsible for loading data to Iceberg.

    Args:
        catalog: Catalog
        table_name: Table name
        data: pyarrow.Table to load
    Returns:
        None
    Throws:
        LoadDataToIcebergError: If error loading data to Iceberg
    '''
    namespace = table_name.split('.')[0]
    catalog.create_namespace_if_not_exists(namespace)

    if not catalog.table_exists(table_name):
        catalog.create_table(table_name, data.schema)
    
    try:
        table = catalog.load_table(table_name)
        table.overwrite(
            data,
            # pyrefly: ignore[unexpected-positional-argument]
            overwrite_filter=EqualTo('date', effective_date.isoformat())
        )
        logger.info(f"Data loaded to Iceberg: {table_name}")
    except Exception as e:
        raise LoadDataToIcebergError(f"Error loading data to Iceberg: {e}") from e