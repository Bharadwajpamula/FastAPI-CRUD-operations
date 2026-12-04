from fastapi import FastAPI

app = FastAPI()

employeeData = [
        {'empId': 1, 'empName': "Raju", 'salary': 35000},
        {'empId': 2, 'empName': "Priya", 'salary': 45000},
        {'empId': 3, 'empName': "Arun", 'salary': 65000},
        {'empId': 4, 'empName': "Sneha", 'salary': 28000},
        {'empId': 5, 'empName': "Kiran", 'salary': 75000},
        {'empId': 6, 'empName': "Divya", 'salary': 55000},
        {'empId': 7, 'empName': "Vijay", 'salary': 30000},
        {'empId': 8, 'empName': "Anjali", 'salary': 85000},
        {'empId': 9, 'empName': "Rahul", 'salary': 40000},
        {'empId': 10, 'empName': "Meena", 'salary': 95000},
        {'empId': 11, 'empName': "Suresh", 'salary': 25000},
        {'empId': 12, 'empName': "Kavya", 'salary': 60000},
        {'empId': 13, 'empName': "Ajay", 'salary': 50000},
        {'empId': 14, 'empName': "Pooja", 'salary': 32000},
        {'empId': 15, 'empName': "Manoj", 'salary': 70000},
        {'empId': 16, 'empName': "Swathi", 'salary': 42000},
        {'empId': 17, 'empName': "Naveen", 'salary': 90000},
        {'empId': 18, 'empName': "Deepa", 'salary': 38000},
        {'empId': 19, 'empName': "Vamsi", 'salary': 55000},
        {'empId': 20, 'empName': "Harika", 'salary': 80000}
]


@app.get("/get/empData")
def getEmpData():
    return employeeData
# http://127.0.0.1:8000/get/empData


@app.get("/get/greaterThan35000")
def getGreaterThan35000():
    result = []
    for i in employeeData:
        if i["salary"] >= 35000:
            result.append(i)
    return result
# http://127.0.0.1:8000/get/greaterThan35000


@app.get("/get/lessThan35000")
def getLessThan35000():
    result = []
    for i in employeeData:
        if i["salary"] < 35000:
            result.append(i)
    return result
# http://127.0.0.1:8000/get/lessThan35000


@app.get("/get/empIdName")
def getEmpId():
    result = []
    for i in employeeData:
        result.append({i["empId"],i["empName"]})
    return result
# http://127.0.0.1:8000/get/empIdName


#post method
@app.post("/add/employee")
def addEmp(empId: int, empName: str, salary: int):
    newEmp = {
        "empId": empId,
        "empName": empName,
        "salary": salary
    }

    employeeData.append(newEmp)

    return {
        'message': "employee added succesfully",
        'employee': newEmp
    }


# delete method
@app.delete("/delete/employee")
def deleteEmployee(empId: int):
    for i in employeeData:
        if i["empId"] == empId:
            employeeData.remove(i)
            return f"record with Employee Id {empId} deleted succesfully"
    return f"record not found with employee ID {empId}"


# put method
@app.put("/update/employee")
def updateEmployee(empId: int, empName: str, salary: int):
    for i in employeeData:
        if i["empId"] == empId:
            i["empName"] = empName
            i["salary"] = salary
            return "record updated successfully"
    return f"record not found with employee ID {empId}"