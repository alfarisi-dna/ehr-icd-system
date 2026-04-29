from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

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
    patient_id: int
    clinical_note: Optional[str] = None

class VisitCreate(VisitBase):
    visit_date: Optional[datetime] = None

class VisitResponse(VisitBase):
    id: int
    visit_date: datetime

    model_config = ConfigDict(from_attributes=True)

# --- Diagnosis Schemas ---

class DiagnosisBase(BaseModel):
    visit_id: int
    icd10_code: str
    icd10_description: Optional[str] = None

class DiagnosisCreate(DiagnosisBase):
    pass

class DiagnosisResponse(DiagnosisBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
