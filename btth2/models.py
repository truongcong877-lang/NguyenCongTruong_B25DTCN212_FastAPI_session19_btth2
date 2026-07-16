from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class ClinicModel(Base):
    __tablename__ = "Clinic"

    id = Column(Integer, primary_key=True)
    clinic_name = Column(String(50), nullable=False)
    specialty = Column(String(50), nullable=False)

    doctors = relationship("Doctor", back_populates="clinic")

class DoctorModel(Base):
    __tablename__ = "Doctor"

    id = Column(Integer, primary_key=True)
    doctor_code = Column(String(10), nullable=False, unique=True)
    salary = Column(Float, nullable=False)

    clinic_id = Column(Integer, ForeignKey("Clinic.id"), nullable=False)

    clinic = relationship("Clinic", back_populates="doctors")
    license = relationship("License", back_populates="doctor", uselist=False)

class LicenseModel(Base):
    __tablename__ = "License"

    id = Column(Integer, primary_key=True)
    license_number = Column(String(10), nullable=False, unique=True)
    issue_by = Column(String(50), nullable=False)

    doctor_id = Column(Integer, ForeignKey("Doctor.id"), nullable=False)

    doctor = relationship("Doctor", back_populates="license")