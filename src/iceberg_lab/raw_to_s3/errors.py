class NbpApiError(Exception):
    """Exception raised for communication errors with the NBP API."""
    pass

class NbpApiDataNotFoundError(NbpApiError):
    """Exception raised for data not found in the NBP API."""
    pass

class NbpApiValidationError(NbpApiError):
    """Exception raised for validation errors in the NBP API."""
    pass