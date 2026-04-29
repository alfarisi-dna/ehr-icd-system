from pydantic import BaseModel, ConfigDict
from datetime import date, datetime
from typing import Optional

# --- Patient Schemas ---

class PatientBase(BaseModel):
    name: str
    date_of_birth: date
    gender: str

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# --- Visit Schemas ---

class VisitBase(BaseModel):
    clinical_note: Optional[str] = None
    visit_date: Optional[datetime] = None

class VisitCreate(VisitBase):
    patient_id: int

class VisitResponse(VisitBase):
    id: int
    patient_id: int
    visit_date: datetime

    model_config = ConfigDict(from_attributes=True)


# --- Diagnosis Schemas ---

class DiagnosisBase(BaseModel):
    icd10_code: str
    icd10_description: Optional[str] = None

class DiagnosisCreate(DiagnosisBase):
    visit_id: int

class DiagnosisResponse(DiagnosisBase):
    id: int
    visit_id: int

    model_config = ConfigDict(from_attributes=True)
