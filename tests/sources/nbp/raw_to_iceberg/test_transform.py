import datetime
from decimal import Decimal

import pytest

from iceberg_lab.sources.nbp.raw_to_iceberg.errors import TransformRawDataError
from iceberg_lab.sources.nbp.raw_to_iceberg.transform import ARROW_SCHEMA, transform


def test_transform_flattens_rates_to_arrow_table(sample_nbp_rates):
    table = transform(sample_nbp_rates, source_file="nbp-rates/2026-12-07/rates.json")

    assert table.schema.equals(ARROW_SCHEMA)
    assert table.num_rows == 2
    assert table.column("currency_code").to_pylist() == ["USD", "EUR"]
    assert table.column("currency_name").to_pylist() == [
        "dolar amerykański",
        "euro",
    ]
    assert table.column("table_no").to_pylist() == ["237/A/NBP/2026", "237/A/NBP/2026"]
    assert table.column("date").to_pylist() == [
        datetime.date(2026, 12, 7),
        datetime.date(2026, 12, 7),
    ]
    assert table.column("mid").to_pylist() == [
        Decimal("4.0919000000"),
        Decimal("4.4395000000"),
    ]
    assert table.column("source_file").to_pylist() == [
        "nbp-rates/2026-12-07/rates.json",
        "nbp-rates/2026-12-07/rates.json",
    ]
    ingested = table.column("ingested_at").to_pylist()
    assert all(ts.tzinfo is not None for ts in ingested)


def test_transform_raises_on_invalid_payload():
    with pytest.raises(TransformRawDataError):
        transform([{"no": "x"}], source_file="bad.json")
