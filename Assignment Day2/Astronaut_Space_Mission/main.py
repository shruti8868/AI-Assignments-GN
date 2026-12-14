from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError #if theres any database error it falls into this

from database.database import Base, engine, SessionLocal
from models.models import Mission

from schemas.schemas import(
    MissionCreate,
    MissionUpdate,
    MissionResponse,
    AstronautUpdate
)

from services import services
app=FastAPI(
    title="Astronaut Space Mission Management API",
    version="1.0.0",
)

#create database tables

Base.metadata.create_all(bind=engine)

#Home route

@app.get("/")
def home():
    return{"message":"Welcome to Astronaut Space Mission Management API"}

# creating mission 

@app.post(
    "/missions",
    response_model=MissionResponse,
    status_code=201
)

def create_mission(mission:MissionCreate):

    db=SessionLocal()

    try:
        new_mission=services.create_mission(db,mission)
        return new_mission

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=404,
            details="mission already exists"
            )
    finally:
        db.close()


#Get all missions

@app.get("/missions", response_model=list[MissionResponse])
def get_all_mission():
    
    db = SessionLocal()

    try:
        missions = services.get_all_mission(db)
        
        return missions

    finally:
        db.close()


@app.get("/missions/{mission_id}",response_model=MissionResponse)
def get_mission_by_id(mission_id: int):
    
    db= SessionLocal()

    try:
        missions= services.get_mission_by_id(db,mission_id)

        if missions is None:
            raise HTTPException(
                status_code=404,
                detail="mission not found"
            )
        
        return missions
    
    finally:
        db.close()

@app.put(
    "/missions/{mission_id}",
    response_model=MissionResponse
)

def update_mission(
    mission_id: int,
    missions: MissionUpdate
):
    
    db=SessionLocal()

    try:
        updated_mission=services.MissionUpdate(
            db,
            mission_id,
            missions
        )

        if updated_mission is None:
            raise HTTPException(
                status_code=404,
                detail="mission not found"
            )

        return updated_mission

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="mission already exists"
        )

    finally:
        db.close()

#4. Delete Customer

@app.delete("/missions/{mission_id}")
def delete_mission(mission_id: int):

    db=SessionLocal()

    try:
        mission=services.MissionUpdate(db,mission_id)

        if mission is None:
            raise HTTPException(
                status_code=404,
                details="mission not found"
            )
        return{
            "message": "mission deleted successfully"
        }
    finally:
        db.close()