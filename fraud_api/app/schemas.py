from pydantic import BaseModel, Field


class FraudRequest(BaseModel):
    age: int = Field(..., gt=0)
    income: float = Field(..., gt=0)
    loan: float = Field(..., ge=0)