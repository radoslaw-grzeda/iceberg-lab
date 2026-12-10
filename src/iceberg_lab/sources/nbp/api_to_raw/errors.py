class NbpApiError(Exception):
    """Exception raised for communication errors with the NBP API."""
    pass

class NbpApiDataNotFoundError(NbpApiError):
    """Exception raised for data not found in the NBP API."""
    pass

class NbpApiValidationError(NbpApiError):
    """Exception raised for validation errors in the NBP API."""
    pass

class S3BucketCreationError(Exception):
    """Exception raised for bucket creation errors in S3."""
    pass

class S3ObjectCreationError(Exception):
    """Exception raised for object creation errors in S3."""
    pass

class S3ClientCreationError(Exception):
    """Exception raised for client creation errors in S3."""
    pass