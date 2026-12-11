from unittest.mock import MagicMock, patch

import pytest
import requests

from iceberg_lab.sources.nbp.api_to_raw.errors import (
    NbpApiDataNotFoundError,
    NbpApiError,
    NbpApiValidationError,
)
from iceberg_lab.sources.nbp.api_to_raw.extract import extract_nbp_data


def _mock_response(status_code: int, payload=None) -> MagicMock:
    response = MagicMock()
    response.status_code = status_code
    response.json.return_value = payload
    return response


@patch("iceberg_lab.sources.nbp.api_to_raw.extract._build_session")
def test_extract_nbp_data_success(mock_build_session, nbp_config, sample_nbp_rates):
    session = MagicMock()
    session.get.return_value = _mock_response(200, sample_nbp_rates)
    mock_build_session.return_value = session

    result = extract_nbp_data(nbp_config)

    assert result[0]["table"] == "A"
    assert result[0]["rates"][0]["code"] == "USD"
    session.get.assert_called_once()
    called_url = session.get.call_args.args[0]
    assert "A/2026-12-07" in called_url
    assert "format=json" in called_url


@patch("iceberg_lab.sources.nbp.api_to_raw.extract._build_session")
def test_extract_nbp_data_not_found(mock_build_session, nbp_config):
    session = MagicMock()
    session.get.return_value = _mock_response(404)
    mock_build_session.return_value = session

    with pytest.raises(NbpApiDataNotFoundError):
        extract_nbp_data(nbp_config)


@patch("iceberg_lab.sources.nbp.api_to_raw.extract._build_session")
def test_extract_nbp_data_server_error(mock_build_session, nbp_config):
    session = MagicMock()
    session.get.return_value = _mock_response(500)
    mock_build_session.return_value = session

    with pytest.raises(NbpApiError, match="500"):
        extract_nbp_data(nbp_config)


@patch("iceberg_lab.sources.nbp.api_to_raw.extract._build_session")
def test_extract_nbp_data_request_exception(mock_build_session, nbp_config):
    session = MagicMock()
    session.get.side_effect = requests.exceptions.ConnectionError("down")
    mock_build_session.return_value = session

    with pytest.raises(NbpApiError, match="Error extracting NBP data"):
        extract_nbp_data(nbp_config)


@patch("iceberg_lab.sources.nbp.api_to_raw.extract._build_session")
def test_extract_nbp_data_validation_error(mock_build_session, nbp_config):
    session = MagicMock()
    session.get.return_value = _mock_response(
        200,
        [
            {
                "table": "B",
                "no": "001/B/NBP/2026",
                "effectiveDate": "2026-12-07",
                "rates": [{"currency": "euro", "code": "EUR", "mid": 4.4}],
            }
        ],
    )
    mock_build_session.return_value = session

    with pytest.raises(NbpApiValidationError):
        extract_nbp_data(nbp_config)
