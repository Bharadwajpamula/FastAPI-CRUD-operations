# Employee Salary Management API

A simple FastAPI application for viewing and managing employee records stored in memory.

## Features

- Retrieve all employee records
- Filter employees with a salary greater than or equal to 35,000
- Filter employees with a salary below 35,000
- Retrieve employee IDs and names
- Add, update, and delete employee records

## Employee Record Format

```json
{
  "empId": 1,
  "empName": "Raju",
  "salary": 35000
}
```

## Requirements

- Python 3.9 or later
- FastAPI
- Uvicorn

Install the dependencies:

```powershell
pip install fastapi uvicorn
```

## Running the Application

From the project directory, start the server:

```powershell
uvicorn employeeSalaryManagement:app --reload
```

The API is available at:

- Base URL: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| Method | Endpoint | Parameters | Description |
|---|---|---|---|
| `GET` | `/get/empData` | None | Returns all employee records |
| `GET` | `/get/greaterThan35000` | None | Returns employees whose salary is at least 35,000 |
| `GET` | `/get/lessThan35000` | None | Returns employees whose salary is below 35,000 |
| `GET` | `/get/empIdName` | None | Returns employee ID and name values |
| `POST` | `/add/employee` | `empId`, `empName`, `salary` | Adds an employee |
| `PUT` | `/update/employee` | `empId`, `empName`, `salary` | Updates an existing employee |
| `DELETE` | `/delete/employee` | `empId` | Deletes an employee |

### Example Requests

Get all employees:

```powershell
curl http://127.0.0.1:8000/get/empData
```

Add an employee:

```powershell
curl -X POST "http://127.0.0.1:8000/add/employee?empId=21&empName=Lokesh&salary=48000"
```

Update an employee:

```powershell
curl -X PUT "http://127.0.0.1:8000/update/employee?empId=1&empName=RajuKumar&salary=40000"
```

Delete an employee:

```powershell
curl -X DELETE "http://127.0.0.1:8000/delete/employee?empId=21"
```

## Data Persistence

Employee data is stored in a Python list. Changes made while the server is running will be lost when the application restarts.
