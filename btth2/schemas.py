from pydantic import BaseModel, ConfigDict
from typing import Optional, Any
from datetime import datetime


class BaseResponse(BaseModel):
    status_code: int
    message: str
    data: Optional[Any] = None
    error: Optional[Any] = None
    timestamp: datetime


class ClinicCreate(BaseModel):
    clinic_name: str
    specialty: str


class DoctorResponse(BaseModel):
    id: int
    doctor_code: str
    salary: float

    model_config = ConfigDict(from_attributes=True)


class ClinicDetailResponse(BaseModel):
    id: int
    clinic_name: str
    specialty: str
    doctors: list[DoctorResponse]

    model_config = ConfigDict(from_attributes=True)


class DoctorUpdate(BaseModel):
    doctor_code: Optional[str] = None
    salary: Optional[float] = None
    clinic_id: Optional[int] = None


class LicenseResponse(BaseModel):
    id: int
    license_number: str
    issue_by: str
    doctor_id: int

    model_config = ConfigDict(from_attributes=True)