from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class Input(BaseModel):
    name: str
    email: EmailStr
    address: str

@app.get("/")
def home():
    return{
        "message":"hello"
    }

@app.post("/insert")
def insert(data:Input):
    connection = mysql.connector.connect(
    host="localhost",
    port = 3306,
    user="root",
    password="qwerty",
    database="College"
    )


# print("Database connected successfully!")

# print("db connected")

# print(connection.is_connected())

    cursor=connection.cursor()

    query="""
    insert into student(name,email,address) values(%s,%s,%s)"""

    values=(data.name, data.email, data.address)

    cursor.execute(query,values)
# print(cursor.fetchone())
    connection.commit()
    return{
        "Fields are": data.name +" "+ data.email+" "+ data.address
    }
