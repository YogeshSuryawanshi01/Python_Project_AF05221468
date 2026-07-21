import numpy as np

print("**************** PAYROLL MANAGEMENT SYSTEM ****************")

class Employee:

    def __init__(self, empid, name, department, salary):
        self.empid = empid
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print("\nEMPLOYEE ID :", self.empid)
        print("NAME :", self.name)
        print("DEPARTMENT :", self.department)
        print("SALARY :", self.salary)


employees = []


def save_file():

    file = open("employees.txt", "w")

    for e in employees:
        file.write(str(e.empid) + "," + e.name + "," + e.department + "," + str(e.salary) + "\n")

    file.close()

    print("RECORD SAVED SUCCESSFULLY")


def load_file():

    try:

        file = open("employees.txt", "r")

        employees.clear()

        for line in file:

            data = line.strip().split(",")

            empid = int(data[0])
            name = data[1]
            department = data[2]
            salary = float(data[3])

            employees.append(Employee(empid, name, department, salary))

        file.close()

    except FileNotFoundError:
        pass


load_file()

while True:

    print("\n================ MENU ================")
    print("1. ADD EMPLOYEE")
    print("2. VIEW EMPLOYEES")
    print("3. SEARCH EMPLOYEE")
    print("4. SALARY ANALYSIS")
    print("5. APPLY INCREMENT")
    print("6. DEPARTMENT MATRIX")
    print("7. GENERATE RANDOM EMPLOYEES")
    print("8. FILTER EMPLOYEES")
    print("9. SAVE RECORDS")
    print("10. EXIT")

    try:

        ch = int(input("ENTER YOUR CHOICE : "))

        if ch == 1:

            empid = int(input("ENTER EMPLOYEE ID : "))
            name = input("ENTER EMPLOYEE NAME : ")
            department = input("ENTER DEPARTMENT : ")
            salary = float(input("ENTER SALARY : "))

            if salary < 0:
                raise ValueError

            employees.append(Employee(empid, name, department, salary))

            print("EMPLOYEE ADDED SUCCESSFULLY")

        elif ch == 2:

            if len(employees) == 0:
                print("NO RECORD FOUND")

            else:
                for e in employees:
                    e.display()

        elif ch == 3:

            eid = int(input("ENTER EMPLOYEE ID : "))

            found = False

            for e in employees:

                if e.empid == eid:
                    e.display()
                    found = True
                    break

            if found == False:
                print("EMPLOYEE NOT FOUND")

        elif ch == 4:

            if len(employees) == 0:
                print("NO RECORD FOUND")

            else:

                salary = np.array([e.salary for e in employees])

                print("\nSALARY LIST")
                print(salary)

                print("\nMEAN :", np.mean(salary))
                print("MEDIAN :", np.median(salary))
                print("STANDARD DEVIATION :", np.std(salary))
                print("HIGHEST :", np.max(salary))
                print("LOWEST :", np.min(salary))

        elif ch == 5:

            if len(employees) == 0:
                print("NO RECORD FOUND")

            else:

                salary = np.array([e.salary for e in employees])

                inc = float(input("ENTER INCREMENT AMOUNT : "))

                newsalary = salary + inc

                print("\nUPDATED SALARIES")
                print(newsalary)

        elif ch == 6:

            if len(employees) == 0:
                print("NO RECORD FOUND")

            else:

                salary = np.array([e.salary for e in employees])

                matrix = salary.reshape(len(salary), 1)

                print("\nSALARY MATRIX")
                print(matrix)

                print("\nTRANSPOSE MATRIX")
                print(matrix.T)

                print("\nTOTAL SALARY")
                print(np.sum(matrix))

        elif ch == 7:

            n = int(input("ENTER NUMBER OF EMPLOYEES : "))

            employees.clear()

            dept = ["HR", "IT", "SALES", "ACCOUNT", "ADMIN"]

            for i in range(n):

                empid = i + 1
                name = "EMPLOYEE" + str(i + 1)
                department = np.random.choice(dept)
                salary = np.random.randint(20000, 100001)

                employees.append(Employee(empid, name, department, salary))

            print("RANDOM EMPLOYEE DATA GENERATED")

        elif ch == 8:

            if len(employees) == 0:
                print("NO RECORD FOUND")

            else:

                salary = np.array([e.salary for e in employees])

                amount = float(input("ENTER MINIMUM SALARY : "))

                result = salary >= amount

                print("\nEMPLOYEES HAVING SALARY >=", amount)

                for i in range(len(employees)):

                    if result[i]:
                        employees[i].display()

        elif ch == 9:

            save_file()

        elif ch == 10:

            save_file()

            print("THANK YOU")

            break

        else:

            print("INVALID CHOICE")

    except ValueError:

        print("INVALID INPUT")

    except Exception as e:

        print("ERROR :", e)