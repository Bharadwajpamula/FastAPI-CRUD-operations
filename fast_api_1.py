
from fastapi import FastAPI

app = FastAPI()

@app.get("/abc")

def empDetails():
    details = [{'empId' : 101, 'empName' : "Bharadwaj", 'empSalary' : 40000},
               {'empId' : 102, 'empName' : "Ramudu", 'empSalary' : 35000},
               {'empId' : 103, 'empName' : "Seetha", 'empSalary' : 50000}]

    for i in details:
        if i['empId'] == 103:
            return {
                'message': i
            }

