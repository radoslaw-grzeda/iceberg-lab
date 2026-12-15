from iceberg_lab.sources.nbp.api_to_raw.errors import NbpApiDataNotFoundError
from iceberg_lab.sources.nbp.api_to_raw.config import NbpConfig
from iceberg_lab.common.config import S3Config
from .load_to_s3 import put_object_to_s3
from .extract import extract_nbp_data
from .errors import NbpApiDataNotFoundError, NbpApiError, S3ObjectCreationError
import logging
import json 
import sys
from datetime import date

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)


def main() -> None:
    nbp_config = NbpConfig()
    s3_config = S3Config()

    try:
        data = extract_nbp_data(nbp_config)
        date_date = nbp_config.resolved_date
        body = json.dumps(data).encode('utf-8')
        key = put_object_to_s3(body, s3_config, date_date)
    except NbpApiDataNotFoundError as e:
        logger.warning(f'NBP API data not found: {e}')
        sys.exit(0)
    except (NbpApiError, S3ObjectCreationError) as e:
        logger.error(f'Pipeline failed: {e}')
        sys.exit(1)

    logger.info(f'NBP data extracted and put to S3: {key}')


if __name__ == "__main__":
    main()