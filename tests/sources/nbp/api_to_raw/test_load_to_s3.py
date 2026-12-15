import json
from datetime import date

from iceberg_lab.common.client import build_s3_client
from iceberg_lab.sources.nbp.api_to_raw.load_to_s3 import put_object_to_s3


def test_put_object_to_s3_writes_json_under_date_prefix(s3_bucket, s3_config, sample_nbp_rates):
    body = json.dumps(sample_nbp_rates).encode("utf-8")

    key = put_object_to_s3(body, s3_config, date.today())

    assert key.startswith(f"{s3_config.prefix}/{date.today().isoformat()}/rates_")
    assert key.endswith(".json")

    client = build_s3_client(s3_config)
    obj = client.get_object(Bucket=s3_config.bucket_name, Key=key)
    assert json.loads(obj["Body"].read()) == sample_nbp_rates


def test_put_object_to_s3_creates_bucket_when_missing(aws_credentials, s3_config, sample_nbp_rates):
    from moto import mock_aws

    body = json.dumps(sample_nbp_rates).encode("utf-8")

    with mock_aws():
        key = put_object_to_s3(body, s3_config, date.today())

        client = build_s3_client(s3_config)
        obj = client.get_object(Bucket=s3_config.bucket_name, Key=key)
        assert json.loads(obj["Body"].read()) == sample_nbp_rates
