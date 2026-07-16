from sqlalchemy.orm import Session
from fastapi import HTTPException

from models import ClinicModel, DoctorModel, LicenseModel
from schemas import ClinicCreate, DoctorUpdate


def create_clinic_service(db: Session, req: ClinicCreate):
    try:
        clinic = ClinicModel(**req.model_dump())

        db.add(clinic)
        db.commit()
        db.refresh(clinic)

        return clinic

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Tạo phòng khám thất bại."
        )


def get_clinic_detail_service(db: Session, clinic_id: int):
    clinic = db.query(ClinicModel).filter(ClinicModel.id == clinic_id).first()

    if clinic is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy phòng khám."
        )

    return clinic


def update_doctor_service(
    db: Session,
    doctor_id: int,
    req: DoctorUpdate
):
    doctor = db.query(DoctorModel).filter(DoctorModel.id == doctor_id).first()

    if doctor is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy bác sĩ."
        )

    try:
        update_data = req.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)

        return doctor

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Cập nhật bác sĩ thất bại."
        )


def delete_license_service(db: Session, license_id: int):
    license_obj = db.query(LicenseModel).filter(LicenseModel.id == license_id).first()

    if license_obj is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy chứng chỉ."
        )

    try:
        db.delete(license_obj)
        db.commit()

        return {
            "message": "Xóa chứng chỉ thành công."
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Xóa chứng chỉ thất bại."
        )