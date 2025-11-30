from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional


class ClientRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=20, description="Client name")
    service_type: str = Field(..., description="Service type: N (normal) or P (priority)")

    @field_validator('service_type')
    @classmethod
    def validate_service_type(cls, v):
        if v not in ['N', 'P']:
            raise ValueError('Service type must be N (normal) or P (priority)')
        if len(v) != 1:
            raise ValueError('Service type must be exactly 1 character')
        return v


class ClientResponse(BaseModel):
    id: int = Field(..., description="Unique client identifier")
    position: int = Field(..., description="Client position in the queue")
    name: str = Field(..., description="Client name")
    arrival_date: datetime = Field(..., description="Client arrival date and time")
    served: bool = Field(..., description="Indicates if the client has been served")
    service_type: str = Field(..., description="Service type: N (normal) or P (priority)")

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ErrorMessage(BaseModel):
    message: str = Field(..., description="Error message")
