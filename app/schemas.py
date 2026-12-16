
from pydantic import BaseModel, Field, field_validator


class EmployeeCreate(BaseModel):
    emp_id: int = Field(gt=0)
    name: str = Field(min_length=1)
    department: str = Field(min_length=1)
    salary: float = Field(gt=0)

    @field_validator("name", "department")
    @classmethod
    def remove_extra_spaces(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty")
        return value


class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    department: str | None = Field(default=None, min_length=1)
    salary: float | None = Field(default=None, gt=0)

    @field_validator("name", "department")
    @classmethod
    def remove_extra_spaces(cls, value):
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty")
        return value
