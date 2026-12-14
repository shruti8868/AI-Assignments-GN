from decimal import Decimal
from pydantic import(BaseModel,Field,field_validator,ConfigDict)

class MissionBase(BaseModel):
    mission_id: int= Field(ge=1)
    astronaut_name: str=Field(min_length=2)
    mission_name: str= Field(min_length=5)
    destination:str= Field(min_length=7)
    mission_duration:int
    mission_status: str=Field()

    @field_validator("mission_duration")
    @classmethod
    def check_duration(cls,value):
        if not 0 < value:
            raise ValueError("Mission duration must be greater than 0")
        return value

    @field_validator("mission_status")
    @classmethod
    def check_status(cls, value):
        if value not in ["Planned", "Active", "Completed"]:
            raise ValueError("mission_status must be Planned, Active or Completed")
        return value

class MissionCreate(MissionBase):
    pass


class MissionUpdate(MissionBase):
    pass

class AstronautUpdate(MissionBase):
    pass

class MissionResponse(MissionBase):
    mission_id: int
    model_config=ConfigDict(from_attributes=True)

