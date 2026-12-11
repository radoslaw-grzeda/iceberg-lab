import datetime
from decimal import Decimal
from unittest.mock import MagicMock, patch

import pyarrow as pa
import pytest

from iceberg_lab.sources.nbp.raw_to_iceberg.errors import (
    BuildCatalogError,
    LoadDataToIcebergError,
)
from iceberg_lab.sources.nbp.raw_to_iceberg.load import build_catalog, load_data_to_iceberg
from iceberg_lab.sources.nbp.raw_to_iceberg.transform import ARROW_SCHEMA


def test_build_catalog_wraps_errors(s3_config):
    with patch(
        "iceberg_lab.sources.nbp.raw_to_iceberg.load.load_catalog",
        side_effect=RuntimeError("catalog down"),
    ):
        with pytest.raises(BuildCatalogError, match="Error building catalog"):
            build_catalog(s3_config)


def test_load_data_to_iceberg_creates_table_when_missing():
    catalog = MagicMock()
    catalog.table_exists.return_value = False
    table = MagicMock()
    catalog.load_table.return_value = table
    data = pa.table(
        {
            "date": [datetime.date(2026, 12, 7)],
            "table_no": ["237/A/NBP/2026"],
            "currency_code": ["USD"],
            "currency_name": ["dolar amerykański"],
            "mid": [Decimal("4.0919000000")],
            "source_file": ["file.json"],
            "ingested_at": [datetime.datetime(2026, 12, 7, tzinfo=datetime.timezone.utc)],
        },
        schema=ARROW_SCHEMA,
    )

    load_data_to_iceberg(
        catalog,
        "nbp.exchange_rates",
        data,
        datetime.date(2026, 12, 7),
    )

    catalog.create_table.assert_called_once_with("nbp.exchange_rates", data.schema)
    table.overwrite.assert_called_once()


def test_load_data_to_iceberg_wraps_overwrite_errors():
    catalog = MagicMock()
    catalog.table_exists.return_value = True
    table = MagicMock()
    table.overwrite.side_effect = RuntimeError("write failed")
    catalog.load_table.return_value = table
    data = pa.table({"date": []}, schema=pa.schema([("date", pa.date32())]))

    with pytest.raises(LoadDataToIcebergError):
        load_data_to_iceberg(
            catalog,
            "nbp.exchange_rates",
            data,
            datetime.date(2026, 12, 7),
        )
