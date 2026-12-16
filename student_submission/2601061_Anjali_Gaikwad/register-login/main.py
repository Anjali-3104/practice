
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class Input(BaseModel):
    name: str
    email: EmailStr
    address: str
    pswd: str

class Login(BaseModel):
    email: EmailStr
    pswd: str

@app.get("/")
def healthcheck():
    return {
        "message": "everything is fine"
    }

@app.post("/register")
def register(data: Input):

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="qwerty",
        database="auth"
    )

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM student WHERE email = %s", (data.email,))
    student = cursor.fetchone()

    if student:
        cursor.close()
        connection.close()
        return "This email already exists"

    cursor.execute(
        "INSERT INTO student(name, email, address, pswd) VALUES (%s,%s,%s,%s)",
        (data.name, data.email, data.address, data.pswd)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return "Registration Successful!"

@app.post("/login")
def login(data: Login):

    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="qwerty",
        database="auth"
    )

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM student WHERE email = %s", (data.email,))
    student = cursor.fetchone()

    if student:
        if student["pswd"] == data.pswd:
            cursor.close()
            connection.close()
            return "Login Successful!"

    cursor.close()
    connection.close()

    return "Invalid Email or Password"
