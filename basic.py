# first FastAPI classes.
# Just examples for defining functions. (python)

# 1
# def first():
#     return "FastAPI class 1"

# print(first())

# 2
# def Registration():
#     name = input("Enter your name: ")
#     return(f"{name}, thankyou for registering with us!")

# print(Registration())


# 3
def empDetails():
    details = [{'empId' : 101, 'empName' : "Bharadwaj", 'empSalary' : 40000},
               {'empId' : 102, 'empName' : "Ramudu", 'empSalary' : 35000},
               {'empId' : 103, 'empName' : "Seetha", 'empSalary' : 50000}]

    for i in details:
        if i['empId'] == 102:
            return i

print(empDetails()) 