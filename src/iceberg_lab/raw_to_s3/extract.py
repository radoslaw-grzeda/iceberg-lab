from requests.sessions import HTTPAdapter
import requests
from .config import NbpConfig
from urllib3.util.retry import Retry
from .errors import NbpApiDataNotFoundError, NbpApiError
import logging

logger = logging.getLogger(__name__)

def _build_session() -> requests.Session:
    '''Build a session with retry strategy.
    
    Returns:
        requests.Session: Session object with retry strategy
    '''
    session = requests.Session()
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504]
    )
    session.mount('https://', HTTPAdapter(max_retries=retry_strategy))
    return session

def extract_nbp_data(config: NbpConfig) -> dict:
    '''Extract NBP data from the API.
    
    Args:
        config: NbpConfig object with API configuration
    Returns:
        dict: NBP data
    Raises:
        NbpApiError: If there is an error extracting NBP data
        NbpApiDataNotFoundError: If the data is not found
    '''

    url = f'{config.api_url}{config.table_type}/{config.table_date}/?format={config.table_format}'
    logger.info(f"Fetching NBP data from {url}")
    
    try:
        response = _build_session().get(url, timeout=30)
    except requests.exceptions.RequestException as e:
        logger.error(f"Error extracting NBP data: {e}")
        raise NbpApiError(f"Error extracting NBP data: {e}")
    
    if response.status_code == 200:
        # walidacja przed
        return response.json()
    if response.status_code == 404:
        logger.error(f"Data not found for {config.table_type}/{config.table_date}/?format={config.table_format}")
        raise NbpApiDataNotFoundError(f"Data not found for {url}")
    
    raise NbpApiError(f"Error extracting NBP data: {response.status_code}")

print(extract_nbp_data(NbpConfig()))