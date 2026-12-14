from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class Input(BaseModel):
    name : str
    email : EmailStr
    address : str


@app.get("/")
def healthcheck():
    return{
        "message":"everything is fine"
    }

@app.get("/student")
def read ():

    connection = mysql.connector.connect(
        host = "localhost",
        port = 3306,
        user = "root",
        password = "qwerty",
        database = "college"

    )

    cursor = connection.cursor(dictionary = True)
    cursor.execute("SELECT * FROM student")
    student = cursor.fetchall()
    cursor.close()
    return student

@app.put("/student")
def update():

    connection = mysql.connector.connect(
        host = "localhost",
        port = 3306,
        user = "root",
        password = "qwerty",
        database = "college"

    )

    cursor = connection.cursor(dictionary = True)

    cursor.execute("UPDATE student SET email = 'Anju@gmail.com' WHERE name = 'Anjali' ")
    connection.commit()
    cursor.execute("SELECT * FROM student")
    student = cursor.fetchall()
    cursor.close()
    return student

@app.delete("/student")
def delete():

    connection = mysql.connector.connect(
        host = "localhost",
        port = 3306,
        user = "root",
        password = "qwerty",
        database = "college"

    )

    cursor = connection.cursor(dictionary = True)

    cursor.execute("DELETE FROM student WHERE name = 'Pradnya' ")
    connection.commit()
    cursor.execute("SELECT * FROM student")
    student = cursor.fetchall()
    cursor.close()
    return student


    