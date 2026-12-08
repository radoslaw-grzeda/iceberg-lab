from pydantic import BaseModel, model_validator
import datetime

class NbpRateDetail(BaseModel):
    currency: str
    code: str
    mid: float

class NbpRate(BaseModel):
    table: str
    no: str
    effectiveDate: str
    rates: list[NbpRateDetail]

@model_validator(mode='before')
def validate_table(self):
    if self.table != 'A':
        raise ValueError('Table must be A')
    return self