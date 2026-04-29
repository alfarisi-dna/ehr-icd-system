from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    date_of_birth = Column(Date, nullable=False)
    gender = Column(String, nullable=False)

    # A patient can have multiple visits
    visits = relationship("Visit", back_populates="patient", cascade="all, delete-orphan")


class Visit(Base):
    __tablename__ = "visits"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    visit_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    clinical_note = Column(Text, nullable=True)

    # Relationships
    patient = relationship("Patient", back_populates="visits")
    # A visit can have multiple diagnoses
    diagnoses = relationship("Diagnosis", back_populates="visit", cascade="all, delete-orphan")


class Diagnosis(Base):
    __tablename__ = "diagnoses"

    id = Column(Integer, primary_key=True, index=True)
    visit_id = Column(Integer, ForeignKey("visits.id"), nullable=False)
    icd10_code = Column(String, index=True, nullable=False)
    icd10_description = Column(String, nullable=True)

    # Relationships
    visit = relationship("Visit", back_populates="diagnoses")
