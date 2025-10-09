from pydantic import BaseModel, Field
from typing import Optional, TypeVar, Generic

T = TypeVar("T", bound=BaseModel)

class ServiceResponse(BaseModel, Generic[T]):
    status_code:int = Field(default=200, description="API Response Status Code")
    status_msg:str = Field(default="Success", description="API Response Message")
    data:Optional[T] = Field(description="API Response Data", default=None)