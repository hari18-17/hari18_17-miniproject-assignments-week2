import csv

f=open("students.csv","a",newline="")
f.close()

def add_student():
    
    print()
    roll=input("Enter roll number: ")
    name=input("Enter name: ")
    marks=input("Enter marks: ")

    file=open("students.csv", "a", newline="")
    writer=csv.writer(file)
    writer.writerow([roll, name, marks])
    file.close()
    print("Student added successfully!")

def search_student():
    
    print()
    roll=input("Enter roll number to search: ")

    file=open("students.csv", "r")
    reader=csv.reader(file)

    found=False

    for row in reader:
        if row[0]==roll:
            print("Roll Number:", row[0])
            print("Name:", row[1])
            print("Marks:", row[2])
            found=True
            break

    file.close()

    if not found:
        print("Student not found!")


def delete_student():

    print()
    roll=input("Enter roll number to delete: ")

    file=open("students.csv", "r")
    reader=csv.reader(file)
    rows=list(reader)
    file.close()

    new_rows=[]
    found=False

    for row in rows:
        if row[0]==roll:
            found=True
        else:
            new_rows.append(row)

    if found:
        file=open("students.csv", "w", newline="")
        writer=csv.writer(file)
        writer.writerows(new_rows)
        file.close()

        print("Student deleted successfully!")
    else:
        print("Student not found!")


def display_students():

    print()
    file=open(filename, "r")
    reader=csv.reader(file)

    print("\n--- STUDENT DETAILS ---")

    for row in reader:
        print(row)

    file.close()
    

print("\n--- STUDENT MANAGEMENT SYSTEM ---\n")
print("1. Add Student\n2. Search Student\n3. Delete Student\n4. Display Students\n5. Exit")
while(1):
    n=int(input("\nEnter your choice: "))

    if n==1:
        add_student()
    elif n==2:
        search_student()
    elif n==3:
        delete_student()
    elif n==4:
        display_students()
    elif n==5:
        print("Exiting Student Management System...")
        break
    else:
        print("Invalid choice!")
