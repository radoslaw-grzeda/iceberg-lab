class DownloadRawDataFromS3Error(Exception):
    ''' Error downloading raw data from S3 '''
    pass

class NoDataFoundInS3Error(Exception):
    ''' Error no data found in S3 '''
    pass

class TransformRawDataError(Exception):
    ''' Error transforming raw data '''
    pass

class BuildCatalogError(Exception):
    ''' Error building catalog '''
    pass

class LoadDataToIcebergError(Exception):
    ''' Error loading data to Iceberg '''
    pass