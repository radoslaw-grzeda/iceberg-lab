import pytest
from moto import mock_aws

from iceberg_lab.common.config import S3Config
from iceberg_lab.sources.nbp.api_to_raw.config import NbpConfig


SAMPLE_NBP_RATES = [
    {
        "table": "A",
        "no": "237/A/NBP/2026",
        "effectiveDate": "2026-12-07",
        "rates": [
            {"currency": "dolar amerykański", "code": "USD", "mid": 4.0919},
            {"currency": "euro", "code": "EUR", "mid": 4.4395},
        ],
    }
]


@pytest.fixture
def sample_nbp_rates() -> list[dict]:
    return SAMPLE_NBP_RATES


@pytest.fixture
def nbp_config() -> NbpConfig:
    return NbpConfig(
        api_url="https://api.nbp.pl/api/exchangerates/tables/",
        table_type="A",
        table_date="2026-12-07",
        table_format="json",
    )


@pytest.fixture
def s3_config() -> S3Config:
    # Use a real AWS-style endpoint so moto can intercept boto3 calls.
    return S3Config(
        endpoint_url="https://s3.amazonaws.com",
        access_key_id="testing",
        secret_access_key="testing",
        region_name="us-east-1",
        bucket_name="raw",
        prefix="nbp-rates",
        iceberg_table_name="nbp.exchange_rates",
        iceberg_rest_endpoint_url="http://localhost:8181",
    )


@pytest.fixture
def aws_credentials(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_SECURITY_TOKEN", "testing")
    monkeypatch.setenv("AWS_SESSION_TOKEN", "testing")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")


@pytest.fixture
def s3_bucket(aws_credentials, s3_config: S3Config):
    with mock_aws():
        import boto3

        client = boto3.client("s3", region_name=s3_config.region_name)
        client.create_bucket(Bucket=s3_config.bucket_name)
        yield client
