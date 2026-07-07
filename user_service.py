from sqlalchemy.orm import Session
from database import Base, engine
from model import User
import uuid6

Base.metadata.create_all(bind=engine)

def create_user_service(db: Session, user_data):
    new_uuid = uuid6.uuid6()
    new_user = {
        "uuid": new_uuid,
        "username": user_data.username,
        "password": user_data.password,
        "fullname": user_data.fullname,
        "age": user_data.age,
        "gender": user_data.gender
    }
    
    new_user = User(**new_user)
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user
    