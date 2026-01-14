class Student:
    def __init__(self, roll, name, marks,department):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.department = department

    def display(self):
        print(f"Roll: {self.roll}, Name: {self.name}, Marks: {self.marks},Department:{self.department}")


class StudentManager:
    def __init__(self):
        self.students = []   
    def is_roll_unique(self,roll):
        for s in self.students:
            if s.roll == roll:
                return False
        return True        

    def add_student(self):
        roll = int(input("Enter Roll Number: "))

        if not self.is_roll_unique(roll):
            print("Roll no is already exists ! Please enter a unique roll number...")
            return
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))
        department = str(input("Enter your department: "))

        student = Student(roll, name, marks,department)
        self.students.append(student)
        print("Student added successfully")

    def view_students(self):
        if not self.students:
            print("No students found....")
            return

        print("\nStudent List")
        for s in self.students:
            s.display()

    def search_student(self):
        roll = int(input("Enter roll number to search: "))
        for s in self.students:
            if s.roll == roll:
                print("Student Found.....:")
                s.display()
                return
        print("Student not found......")

    def delete_student(self):
        roll = int(input("Enter roll number to delete: "))
        for s in self.students:
            if s.roll == roll:
                self.students.remove(s)
                print("Student deleted successfully!")
                return
        print("Student not found.....")

    def sort_by_marks(self):
        self.students.sort(key=lambda x: x.marks, reverse=True)
        print("✅ Students sorted by marks (High to Low).")


def main():
    manager = StudentManager()

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Sort by Marks")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            manager.search_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            manager.sort_by_marks()
        elif choice == "6":
            print(" Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")


main()
