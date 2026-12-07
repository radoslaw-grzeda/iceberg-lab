class NbpApiError(Exception):
    """Exception raised for errors in the NBP API."""
    pass

class NbpApiDataNotFoundError(NbpApiError):
    """Exception raised for data not found in the NBP API."""
    pass

class NbpApiServerError(NbpApiError):
    """Exception raised for server errors in the NBP API."""
    pass

class NbpApiBadRequestError(NbpApiError):
    """Exception raised for bad request errors in the NBP API."""
    pass

class NbpApiMethodNotAllowedError(NbpApiError):
    """Exception raised for method not allowed errors in the NBP API."""
    pass