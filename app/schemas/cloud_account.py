
from pydantic import BaseModel, ConfigDict, Field


class CloudAccountCreate(BaseModel):
    account_name: str = Field(min_length=2, max_length=100)
    provider: str = Field(min_length=2, max_length=50)
    account_identifier: str = Field(min_length=3, max_length=100)
    region: str = Field(min_length=2, max_length=100)


class CloudAccountResponse(BaseModel):
    id: int
    account_name: str
    provider: str
    account_identifier: str
    region: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

