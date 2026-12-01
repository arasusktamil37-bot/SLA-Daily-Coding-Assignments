#Exception handlind
#1. List Index Handling

students = ["Arun", "Bala", "David", "John", "Kumar"]

try:
    index = int(input("Enter the index number (0-4): "))

    print("Student Name:", students[index])

except ValueError:
    print("Error: Please enter a valid integer.")

except IndexError:
    print("Error: Invalid index! Please enter a number between 0 and 4.")

#File Handling
#1. Student Details
student_name = input("Enter Student Name: ")
student_age = input("Enter Student Age: ")
student_course = input("Enter Student Course: ")

with open("student.txt", "w") as file:
    file.write("STUDENT DETAILS\n")
    file.write("Name: " + student_name + "\n")
    file.write("Age: " + student_age + "\n")
    file.write("Course: " + student_course + "\n")

print("\nStudent details stored successfully!")

with open("student.txt", "r") as file:
    data = file.read()

print("\nSTORED STUDENT DETAILS")
print(data)


#2. Multiple Lines
with open("notes.txt", "w") as file:

    file.write("Python is a programming language.\n")
    file.write("I am learning Python programming.\n")
    file.write("File handling is an important concept.\n")
    file.write("Python supports object oriented programming.\n")
    file.write("Practice makes programming better.\n")

print("Sentences written successfully!")

with open("notes.txt", "r") as file:

    lines = file.readlines()

    print("\nCONTENT OF NOTES FILE")

    for line in lines:
        print(line.strip())

    total_lines = len(lines)

    print("\nTotal Number of Lines:", total_lines)



