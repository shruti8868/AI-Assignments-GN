from sqlalchemy import(Column,Integer,String,Numeric)
from config.database import Base

class EmployeeLeave(Base):
    __tablename__="employee_leaves"

    leave_id=Column(
        Integer,
        primary_key=True,
        index=True,
        unique=True
    )

    employee_name=Column(
        String(100),
        nullable=False
    )

    department=Column(
        String(100),
        nullable=False   
    )

    leave_type=Column(
        String(100),
        nullable=False
    )

    number_of_days=Column(
        Integer,
        nullable=False
    )

    approval_status=Column(
            String(50),
            nullable=False
    )


'''structure of the database table'''