import os
import csv

def create_default_csv(filename):
    if not os.path.exists(filename):
        data = []
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(data)
        print(f"{filename} created with default data.")

class Student:
    def __init__(self, idno, first_name, last_name, course, year):
        self.idno = idno
        self.first_name = first_name
        self.last_name = last_name
        self.course = course
        self.year = int(year)

    def __str__(self):
        return f"{self.idno:<15} {self.first_name:<10} {self.last_name:<10} {self.course:<10} {self.year:>4}"

class StudentManager:
    def __init__(self, filename):
        self.filename = filename
        self.slist = []

    def loader(self):
        try:
            with open(self.filename, newline='') as csvfile:
                reader = csv.reader(csvfile)
                self.slist = []
                for row in reader:
                    if len(row) == 5:
                        idno, first_name, last_name, course, year = row
                        student = Student(idno, first_name, last_name, course, year)
                        self.slist.append(student)
        except FileNotFoundError:
            print(f"File '{self.filename}' not found. Starting with empty list.")
            self.slist = []

    def updater(self):
        with open(self.filename, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            for student in self.slist:
                writer.writerow([student.idno, student.first_name, student.last_name, student.course, student.year])

    def addrecord(self, s: Student) -> bool:
        if self.findrecord(s.idno) is None:
            self.slist.append(s)
            self.updater()
            return True
        return False

    def findrecord(self, idno: str) -> Student:
        for student in self.slist:
            if student.idno == idno:
                return student
        return None

    def deleterecord(self, idno: str) -> bool:
        student = self.findrecord(idno)
        if student:
            self.slist.remove(student)
            self.updater()
            return True
        return False

    def updaterecord(self, idno: str, first_name=None, last_name=None, course=None, code=None) -> Student:
        student = self.findrecord(idno)
        if student:
            if first_name:
                student.first_name = first_name
            if last_name:
                student.last_name = last_name
            if course:
                student.course = course
            if code is not None:
                student.code = code
            self.updater()
            return student
        return None

    def print_all(self):
        if not self.slist:
            print("No records to show.")
            return
        print(f"{'ID':<10} {'First':<10} {'Last':<12} {'Course':<10} {'Code':>4}")
        print("-" * 50)
        for student in self.slist:
            print(f"{student.idno:<10} {student.first_name:<10} {student.last_name:<12} {student.course:<10} {student.year:>4}")

def menu():
    print("\nStudent Record Manager Menu")
    print("1. View all records")
    print("2. Search for a record by ID")
    print("3. Add a new record")
    print("4. Delete a record")
    print("5. Update a record")
    print("6. Exit")

def app():
    os.system('cls' if os.name == 'nt' else 'clear')
    filename = 'student.csv'
    create_default_csv(filename)
    manager = StudentManager(filename)
    manager.loader()

    while True:
        menu()
        choice = input("Enter choice (1-6): ").strip()

        if choice == '1':
            manager.print_all()

        elif choice == '2':
            idno = input("Enter student ID to search: ").strip()
            student = manager.findrecord(idno)
            if student:
                print("\nRecord found:")
                print(student)
            else:
                print("Record not found.")

        elif choice == '3':
            idno = input("Enter ID: ").strip()
            if manager.findrecord(idno):
                print("ID already exists. Cannot add.")
                continue
            first_name = input("Enter first name: ").strip()
            last_name = input("Enter last name: ").strip()
            course = input("Enter Course: ").strip()
            try:
                year = int(input("Enter Year: ").strip())
            except ValueError:
                print("Invalid number. Must be an integer.")
                continue
            new_student = Student(idno, first_name, last_name, course, year)
            if manager.addrecord(new_student):
                print("Record added successfully.")
            else:
                print("Failed to add record.")

        elif choice == '4':
            idno = input("Enter ID to delete: ").strip()
            if manager.deleterecord(idno):
                print("Record deleted successfully.")
            else:
                print("Record not found.")

        elif choice == '5':
            idno = input("Enter ID to update: ").strip()
            student = manager.findrecord(idno)
            if not student:
                print("Record not found.")
                continue
            print("Leave blank if no change.")
            first_name = input(f"Enter new first name [{student.first_name}]: ").strip() or None
            last_name = input(f"Enter new last name [{student.last_name}]: ").strip() or None
            course = input(f"Enter new course [{student.course}]: ").strip() or None
            year_input = input(f"Enter new year [{student.year}]: ").strip()
            year = int(year_input) if year_input else None

            manager.updaterecord(idno, first_name, last_name, course, year)
            print("Record updated successfully.")

        elif choice == '6':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    app()
