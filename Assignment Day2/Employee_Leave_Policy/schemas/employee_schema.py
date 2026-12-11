from decimal import Decimal
from pydantic import BaseModel, ConfigDict, field_validator, Field


class EmployeeBase(BaseModel):
    employee_name: str=Field(min_lenth=2)
    department: str=Field(min_lenth=2)
    leave_type: str
    number_of_days: int
    approval_status: str

    @field_validator("number_of_days")
    @classmethod
    def check_days(cls, value):
        if not 1 <= value <= 30:
            raise ValueError("number_of_days must be between 1 and 30")
        return value

    @field_validator("approval_status")
    @classmethod
    def check_status(cls, value):
        if value not in ["Pending", "Approved", "Rejected"]:
            raise ValueError("approval_status must be Pending, Approved, or Rejected")
        return value


class RecordCreate(EmployeeBase):
    pass


class RecordUpdate(EmployeeBase):
    pass


class RecordResponse(EmployeeBase):
    model_config = ConfigDict(from_attributes=True)
    leave_id: int

'''validation is being done here '''