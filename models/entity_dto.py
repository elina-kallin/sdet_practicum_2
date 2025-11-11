from pydantic import BaseModel
from typing import Optional, List


class AdditionRequest(BaseModel):
    additional_info: Optional[str] = None
    additional_number: Optional[int] = None


class AdditionResponse(AdditionRequest):
    id: Optional[int] = None


class EntityRequest(BaseModel):
    addition: Optional[AdditionRequest] = None
    important_numbers: Optional[List[int]] = None
    title: Optional[str] = None
    verified: Optional[bool] = None


class EntityResponse(EntityRequest):
    id: Optional[int] = None
