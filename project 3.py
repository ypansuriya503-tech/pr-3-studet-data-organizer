# Project 3: Student Data Organizer:-
#welcome:-

print("---Welcome to Student Data Organizer---")
print("Welcome to Yagnik's 3rd Project")
'''
In this project this concepts are used:

1. Built-in Functions
2. Built-in Methods
3. Collection Data Types
4. Conditional Statements
5. Loops

'''
#List:-
students = []
#Dictionary:-
student_data = {}
while True:

    print("\n1. Add Student")
    print("2. Display All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display Subjects")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

# Add Student

    if choice == 1:

        s_id = int(input("Enter Student ID: "))

        if s_id in student_data:
            print("Student ID Already Exists!")
            continue

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        grade = input("Enter Grade: ")
        dob = input("Enter Date of Birth: ")
        subjects = input("Enter Subjects: ").split(",")

        student = {                      
     # Tuple:-
            "identity": (s_id, dob),
            "name": name,
            "age": age,
            "grade": grade,
            "subjects": subjects
        }
        students.append(student)
        student_data[s_id] = student
        print("Student Added Successfully!")

    # Display All Students

    elif choice == 2:

        if len(students) == 0:
            print("No Students Found!")

        else:
            for student in students:

                print("\nStudent ID:", student["identity"][0])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Grade:", student["grade"])
                print("DOB:", student["identity"][1])
                print("Subjects:", student["subjects"])

    # Update Student

    elif choice == 3:

        s_id = int(input("Enter Student ID: "))

        for student in students:

            if student["identity"][0] == s_id:

                student["age"] = int(input("Enter New Age: "))
                student["subjects"] = input("Enter New Subjects: ").split(",")

                print("Student Updated Successfully!")
                break

        else:
            print("Student Not Found!")

# Delete Student

    elif choice == 4:

        s_id = int(input("Enter Student ID: "))

        for i in range(len(students)):

            if students[i]["identity"][0] == s_id:

                del students[i]
                del student_data[s_id]

                print("Student Deleted Successfully!")
                break
        else:
            print("Student Not Found!")

    # Display Unique Subjects

    elif choice == 5:

        #set:-
        subjects = set()

        for student in students:

            subjects.update(student["subjects"])

        print("Subjects Offered:", subjects)

    # Exit

    elif choice == 6:

        print("Thank You for using Student Data Organizer")
        break

    else:

        print("Invalid Choice!")
