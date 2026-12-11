import pytest
from pydantic import ValidationError

from iceberg_lab.sources.nbp.api_to_raw.models import NbpRate, NbpRateResponse


def test_nbp_rate_response_accepts_valid_table_a(sample_nbp_rates):
    parsed = NbpRateResponse.model_validate(sample_nbp_rates)

    assert len(parsed.root) == 1
    assert parsed.root[0].table == "A"
    assert parsed.root[0].rates[0].code == "USD"


def test_nbp_rate_rejects_non_a_table():
    with pytest.raises(ValidationError, match="Table must be A"):
        NbpRate.model_validate(
            {
                "table": "B",
                "no": "001/B/NBP/2026",
                "effectiveDate": "2026-12-07",
                "rates": [{"currency": "euro", "code": "EUR", "mid": 4.4}],
            }
        )


def test_nbp_rate_response_rejects_missing_rates():
    with pytest.raises(ValidationError):
        NbpRateResponse.model_validate(
            [
                {
                    "table": "A",
                    "no": "237/A/NBP/2026",
                    "effectiveDate": "2026-12-07",
                }
            ]
        )
