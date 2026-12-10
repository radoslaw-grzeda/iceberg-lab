from pydantic import BaseModel
import datetime
import decimal

class ExchangeRates(BaseModel):
    date: datetime.date
    table_no: str
    currency_code: str
    currency_name: str
    mid: decimal.Decimal
    source_file: str
    ingested_at: datetime.datetime