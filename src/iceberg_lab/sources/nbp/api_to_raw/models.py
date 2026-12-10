from pydantic import BaseModel, model_validator, RootModel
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

    @model_validator(mode='after')
    def validate_table(self):
        if self.table != 'A':
            raise ValueError(f'Table must be A, got {self.table}')
        return self

class NbpRateResponse(RootModel[list[NbpRate]]):
    pass