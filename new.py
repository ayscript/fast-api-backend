from database import db
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import text
import os
from dotenv import load_dotenv
import bcrypt
import uvicorn

load_dotenv()

app = FastAPI(title="Simple App", version="1.0.0")

# To post, first create  a class that inherit BaseModel
class simple(BaseModel):
    name: str = Field(..., example="Sam Larry")
    email: str= Field(..., example="SamLarry@gmail.com")
    password: str= Field(..., example="Sam123")

@app.post("/signup")
def signup(input: simple):
    try:

        duplicate_query=text("""
            SELECT * FROM users
            WHERE email = :email
                            """)
        existing = db.execute(duplicate_query, {"email": input.email})
        if existing:
            raise HTTPException(status_code=400, detail="Email already exists")
                   

        query = text("""
            INSERT INTO users (name, email, password)
            VALUES (:name, :email, :password)  
        """)
        salt = bcrypt.gensalt()
        hashedPassword = bcrypt.hashpw(input.password.encode('utf-8'), salt)
        print(hashedPassword)

        db.execute(query, {"name": input.name, "email": input.email, "password": input.password})
        db.commit()

        return {"message": "User cretaed successfully",
                "data": {"name": input.name, "email": input.email}}
    except Exception as e:
        raise HTTPException(status_code=500, detail = e)
    
if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("host"), 
        port=int(os.getenv("port")))