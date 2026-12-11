import datetime
import json
from unittest.mock import MagicMock, patch

import pytest

from iceberg_lab.sources.nbp.raw_to_iceberg.errors import (
    DownloadRawDataFromS3Error,
    NoDataFoundInS3Error,
)
from iceberg_lab.sources.nbp.raw_to_iceberg.extract import extract_from_s3


def test_extract_from_s3_raises_when_no_contents_key(s3_bucket, s3_config):
    with pytest.raises(NoDataFoundInS3Error, match="2026-12-11"):
        extract_from_s3(s3_config, date_when=datetime.date(2026, 12, 11))


def test_extract_from_s3_downloads_first_object(s3_bucket, s3_config, sample_nbp_rates):
    day = datetime.date(2026, 12, 7)
    key = f"{s3_config.prefix}/{day.isoformat()}/rates_10:00:00.json"
    s3_bucket.put_object(
        Bucket=s3_config.bucket_name,
        Key=key,
        Body=json.dumps(sample_nbp_rates).encode("utf-8"),
    )

    file_name, raw_data, date_when = extract_from_s3(s3_config, date_when=day)

    assert file_name == key
    assert raw_data == sample_nbp_rates
    assert date_when == day


def test_extract_from_s3_wraps_download_errors(s3_config):
    mock_client = MagicMock()
    mock_client.list_objects.return_value = {
        "Contents": [{"Key": "nbp-rates/2026-12-07/rates_10:00:00.json"}]
    }
    mock_client.get_object.side_effect = RuntimeError("boom")

    with patch(
        "iceberg_lab.sources.nbp.raw_to_iceberg.extract.build_s3_client",
        return_value=mock_client,
    ):
        with pytest.raises(DownloadRawDataFromS3Error):
            extract_from_s3(s3_config, date_when=datetime.date(2026, 12, 7))
