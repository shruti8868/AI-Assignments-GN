from sqlalchemy import (Column,Integer,String,Numeric)
from database.database import Base

class Mission(Base):
    __tablename__= "mission"

    mission_id=Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    astronaut_name=Column(
        String(100),
        nullable=False
    )

    mission_name=Column(
        String(100),
        nullable=False,
        unique=True
    )

    destination=Column(
        String(100),
        nullable=False
    )

    mission_duration=Column(
        Integer,
        nullable=False
    )

    mission_status=Column(
            String(50),
            nullable=False
    )
    


'''structure of the database table'''


