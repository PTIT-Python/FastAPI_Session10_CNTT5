from fastapi import FastAPI, status, HTTPException, Depends
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from database import get_db
import user_service
import json

class UserCreate(BaseModel):
    username: str
    password: str
    fullname: str
    age: int
    gender: str
    
    model_config = ConfigDict(from_attributes=True)

app = FastAPI()

# region ==================== Health ====================
@app.get("/health", tags=["Health"], status_code=status.HTTP_200_OK)
def get_health():
    return {
        "message": "App is running..."
    }
# endregion ========================================================

# region ==================== Database Connection ====================
@app.get("/database", tags=["Database"], status_code=status.HTTP_200_OK)
def get_database_connection(db: Session = Depends(get_db)):
    try:   
        db.execute(text("SELECT 1"))
        
        return {
            "message": "Kết nối Database thành công"
        }
        
    except Exception as e:
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Kết nối Database thất bại")
# endregion ========================================================

# region ==================== Users ====================
@app.post("/users", tags=["Users"], status_code=status.HTTP_201_CREATED)
def create_user(body: UserCreate, db: Session = Depends(get_db)):
    try:
        user_create = user_service.create_user_service(db, body)
        
        return JSONResponse({
            "status": "success",
            "message": "Tạo user thành công",
            "data": user_create.model_dump()
        })
        
    except Exception as e:
        print(e)
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi tạo user")

# endregion ========================================================

'''
    1. Tạo kết nối Database (Database url, engine, session local)
    2. Tạo hàm quản lý vòng đời database
    3. Tạo route kiểm tra kết nối database
    4. Tạo model cấu trúc cho bảng (User) trong database
    5. Tạo service để thêm người dùng vào, lấy thông tin người dùng ra (all, id)
    6. Tạo route post và get
'''
