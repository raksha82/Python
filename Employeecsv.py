import csv
with open("employee.csv","w",newline="") as f:
    writerObj = csv.writer(f)
    writerObj.writerow(["EID", "ENAME", "ESALARY", "EADDRESS"])
    no = int(input("Enter no. of Employees: "))
    for i in range(no):
        eid = input("Enter Employee ID: ")
        ename = input("Enter Employee Name: ")
        esalary = input("Enter Employee Salary: ")
        eaddress = input("Enter Employee Address: ")
        writerObj.writerow([eid,ename, esalary, eaddress])
