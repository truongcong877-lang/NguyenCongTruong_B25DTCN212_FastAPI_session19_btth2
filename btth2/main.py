from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from datetime import datetime

from database import Base, engine, get_db
from schemas import (
    BaseResponse,
    ClinicCreate,
    ClinicDetailResponse,
    DoctorUpdate,
    LicenseResponse
)
from service import (
    create_clinic_service,
    get_clinic_detail_service,
    update_doctor_service,
    delete_license_service
)

app = FastAPI(title="Healthcare Management API")

Base.metadata.create_all(bind=engine)


@app.post("/clinics", status_code=status.HTTP_201_CREATED)
def create_clinic(
    req: ClinicCreate,
    db: Session = Depends(get_db)
):
    clinic = create_clinic_service(db, req)

    return BaseResponse(
        status_code=201,
        message="Tạo phòng khám thành công.",
        data=clinic,
        error=None,
        timestamp=datetime.now()
    )


@app.get(
    "/clinics/{clinic_id}",
    response_model=ClinicDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_clinic_detail(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    return get_clinic_detail_service(db, clinic_id)


@app.patch("/doctors/{doctor_id}", status_code=status.HTTP_200_OK)
def update_doctor(
    doctor_id: int,
    req: DoctorUpdate,
    db: Session = Depends(get_db)
):
    doctor = update_doctor_service(db, doctor_id, req)

    return BaseResponse(
        status_code=200,
        message="Cập nhật bác sĩ thành công.",
        data=doctor,
        error=None,
        timestamp=datetime.now()
    )


@app.delete("/licenses/{license_id}", status_code=status.HTTP_200_OK)
def delete_license(
    license_id: int,
    db: Session = Depends(get_db)
):
    result = delete_license_service(db, license_id)

    return BaseResponse(
        status_code=200,
        message=result["message"],
        data=None,
        error=None,
        timestamp=datetime.now()
    )