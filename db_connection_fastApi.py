from fastapi import FastAPI
import MySQLdb

app = FastAPI()

@app.get("/get/db_data")

def sqlData():
    con = MySQLdb.connect(
        user = 'root',
        host = 'localhost',
        database = 'db_fastApi_119',
        password = '1234'
    )

    cursor = con.cursor()

    sql = "select * from emp"

    cursor.execute(sql)

    data = cursor.fetchall()

    return {
        'data': data
    }


@app.get("/get/{empId}")

def getEmpIdData(empId: int):
    con = MySQLdb.connect(
        user= 'root',
        host = 'localhost',
        database = 'db_fastApi_119',
        password = '1234'
    )
    cursor = con.cursor()
    
    sql = f"select * from emp where empId = {empId}"

    cursor.execute(sql)
    data = cursor.fetchall()
    

    return{
        'data': data
    }