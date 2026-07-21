import numpy as np
import random

print("**************** STUDENT PERFORMANCE ANALYTICS SYSTEM ****************")

class Student:

    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print("\nROLL NO :", self.roll)
        print("NAME :", self.name)
        print("MARKS :", self.marks)


students = []


def save_file():
    file = open("students.txt", "w")

    for s in students:
        data = str(s.roll) + "," + s.name + "," + ",".join(map(str, s.marks))
        file.write(data + "\n")

    file.close()
    print("RECORD SAVED SUCCESSFULLY")


def load_file():
    try:
        file = open("students.txt", "r")

        students.clear()

        for line in file:
            data = line.strip().split(",")

            roll = int(data[0])
            name = data[1]
            marks = list(map(int, data[2:]))

            students.append(Student(roll, name, marks))

        file.close()

    except FileNotFoundError:
        pass


load_file()

while True:

    print("\n================ MENU ================")
    print("1. ADD STUDENT")
    print("2. VIEW STUDENTS")
    print("3. SEARCH STUDENT")
    print("4. ANALYZE MARKS")
    print("5. APPLY GRACE MARKS")
    print("6. MATRIX OPERATIONS")
    print("7. GENERATE RANDOM DATA")
    print("8. PASS FAIL LIST")
    print("9. TOPPERS")
    print("10. SAVE RECORDS")
    print("11. EXIT")

    try:
        ch = int(input("ENTER YOUR CHOICE : "))

        if ch == 1:

            roll = int(input("ENTER ROLL NO : "))
            name = input("ENTER NAME : ")

            marks = []

            for i in range(5):
                m = int(input("ENTER MARKS OF SUBJECT " + str(i + 1) + " : "))
                marks.append(m)

            students.append(Student(roll, name, marks))

            print("STUDENT ADDED SUCCESSFULLY")

        elif ch == 2:

            if len(students) == 0:
                print("NO RECORD FOUND")

            else:
                for s in students:
                    s.display()

        elif ch == 3:

            r = int(input("ENTER ROLL NO TO SEARCH : "))

            found = False

            for s in students:
                if s.roll == r:
                    s.display()
                    found = True
                    break

            if found == False:
                print("STUDENT NOT FOUND")

        elif ch == 4:

            if len(students) == 0:
                print("NO DATA AVAILABLE")

            else:

                marks = np.array([s.marks for s in students])

                print("\nTOTAL MARKS")
                print(np.sum(marks, axis=1))

                print("\nAVERAGE")
                print(np.mean(marks, axis=1))

                print("\nMEDIAN")
                print(np.median(marks, axis=1))

                print("\nSTANDARD DEVIATION")
                print(np.std(marks, axis=1))

                print("\nMINIMUM")
                print(np.min(marks, axis=1))

                print("\nMAXIMUM")
                print(np.max(marks, axis=1))

        elif ch == 5:

            if len(students) == 0:
                print("NO DATA AVAILABLE")

            else:

                marks = np.array([s.marks for s in students])

                grace = np.array([5])

                new_marks = marks + grace

                print("\nMARKS AFTER GRACE")

                print(new_marks)

        elif ch == 6:

            if len(students) == 0:
                print("NO DATA AVAILABLE")

            else:

                marks = np.array([s.marks for s in students])

                print("\nORIGINAL MATRIX")
                print(marks)

                print("\nTRANSPOSE MATRIX")
                print(marks.T)

                print("\nTOTAL OF EACH SUBJECT")
                print(np.sum(marks, axis=0))

        elif ch == 7:

            n = int(input("HOW MANY RANDOM STUDENTS : "))

            students.clear()

            for i in range(n):

                roll = i + 1

                name = "STUDENT" + str(i + 1)

                marks = list(np.random.randint(35, 101, 5))

                students.append(Student(roll, name, marks))

            print("RANDOM DATA GENERATED")

        elif ch == 8:

            if len(students) == 0:
                print("NO DATA AVAILABLE")

            else:

                total = np.array([sum(s.marks) for s in students])

                average = total / 5

                result = average >= 40

                print("\nPASS STUDENTS")

                for i in range(len(students)):
                    if result[i]:
                        print(students[i].name, average[i])

                print("\nFAIL STUDENTS")

                for i in range(len(students)):
                    if result[i] == False:
                        print(students[i].name, average[i])

        elif ch == 9:

            if len(students) == 0:
                print("NO DATA AVAILABLE")

            else:

                total = np.array([sum(s.marks) for s in students])

                highest = np.max(total)

                print("\nTOPPER")

                for i in range(len(students)):
                    if total[i] == highest:
                        students[i].display()
                        print("TOTAL :", highest)

        elif ch == 10:

            save_file()

        elif ch == 11:

            save_file()

            print("THANK YOU")

            break

        else:
            print("INVALID CHOICE")

    except ValueError:
        print("PLEASE ENTER VALID INPUT ONLY")

    except Exception as e:
        print("ERROR :", e)