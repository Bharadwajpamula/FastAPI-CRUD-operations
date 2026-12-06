
from fastapi import FastAPI
import MySQLdb


app = FastAPI()

@app.get("/delete/{empId}")

def deleteRecord(empId: int):
    db = MySQLdb.connect(
        user = 'root',
        host = 'localhost',
        database = 'db_fastApi_119',
        password = '1234'
    )

    cursor = db.cursor()

    query = f"DELETE FROM emp WHERE empId = {empId}"
    cursor.execute(query)
    db.commit()
    return{
        'message' : f"Successfully deleted {empId} record!"
    }


@app.get("/insert/{empId},{empName},{salary}")

def insertRecord(empId: int, empName: str, salary: int):
    db = MySQLdb.connect(
            user = 'root',
            host = 'localhost',
            database = 'db_fastApi_119',
            password = '1234'
        )

    cursor = db.cursor()
    query = f"INSERT INTO emp VALUES ({empId}, {empName}, {salary})"

    cursor.execute(query)
    db.commit()
    return{
        'message' : "inserted a record successfully"
    }


@app.get("/")

def updateRecord():
    db = MySQLdb.connect(
        user = 'root',
        host = 'localhost',
        database = 'db_fastApi_119',
        password = '1234'
    )

    cursor = db.cursor()

    query = f"UPDATE emp SET"