from sqlalchemy.orm import Session  #here sqlalchemy.orm is module and session can be class or function
from models.models import Mission # here models.customer_model is module and customer is class or function.

#1. Get all customers

def get_all_mission(db: Session):
    return db.query(Mission).all()


#2. Get Customer by Id

def get_mission_by_id(db: Session, mission_id: int):
    return db.query(Mission).filter(
        Mission.mission_id == mission_id
    ).first()


#3. Add Customer

def create_mission(db: Session, mission):
    new_mission=Mission(**Mission.model_dump()) #** refers to keyword argument and Model_dump converts python object topython dictionary object

    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)
# the above commands are used to finally update the perform the functions in the database.
    return new_mission

#4. Delete customer

def delete_mission(db: Session, mission_id: int):
    mission = get_mission_by_id(db, mission_id)

    if mission is None:
        return None

    db.delete(mission)
    db.commit()

    return mission


#5. Update Customer

def update_mission_details(db: Session, mission_id: int, mission):
    existing_mission= get_mission_by_id(db,mission_id)

    if existing_mission is None:
        return None

    existing_mission.astronaut_name = Mission.astronaut_name
    existing_mission.mission_name = Mission.mission_name
    existing_mission.destination=Mission.destination
    existing_mission.mission_duration= Mission.mission_duration
    existing_mission.mission_status=Mission.mission_status

    db.commit()
    db.refresh(existing_mission)

    return existing_mission

#if we only search for records we dont need to push the commit command as we are only reading the file.


