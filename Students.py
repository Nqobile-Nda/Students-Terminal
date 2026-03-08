import json
import sys
import os
from colorama import Fore, init

init(autoreset=True)

FILE_PATH = os.path.join("json", "Students.json")

def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            students = json.load(file)["students"]

    except FileNotFoundError:
        students = []
        with open(FILE_PATH, "w") as file:
            json.dump({"students": students}, file, indent=4)
            print("File not found. A new file has been created.")  
            
    except json.JSONDecodeError:
        students = []
        with open(FILE_PATH, "w") as file:
            json.dump({"students": students}, file, indent=4)
        print("Error decoding JSON. Starting with an empty student list.")
        
    return students


def update_students(students):
    with open(FILE_PATH, "w") as file:
        json.dump({"students": students}, file, indent=4)


def view_students(students):
    print(f"\n{Fore.MAGENTA}STUDENT LIST({len(students)}):")
    if not students:
        print(f"{Fore.RED}There are no students in the list")
    for i, student in enumerate (students, start=1):
        print(f"{i}. {student.title()}")


def add_students(students):
    while True:
        student = input("What is the name of the student? ($exit): ").strip().lower()
        
        if student == "$exit":
            print("Exiting...")
            break

        elif student == "":
            print(f"{Fore.RED}This field cannot be left empty!")
        
        elif len(student) < 3:
            print(f"{Fore.RED}This field cannot be less than three characters!")

        elif not all(word.isalpha() for word in student.split()):
            print(f"{Fore.RED}This field can only contain alphabetic characters!")
        
        elif student in students:
            print(f"{Fore.YELLOW}{student.title()} is already in the list!")

        else:
            students.append(student)
            update_students(students)
            print(f"{Fore.GREEN}{student.title()} has been added.")


def delete_student(students):
    print(f"\n{Fore.MAGENTA}DELETING STUDENT")
    while True:

        if not students:
            print(f"{Fore.RED}There are currently no students in the list to delete.")
            break

        else:
            view_students(students)
            name = input("Name of student you want to delete? ($exit): ").lower().strip()
            if name == "$exit":
                print("Exiting...")
                break

            elif name in students:
                confirmation_prompt = input(f"Are you sure you want to delete {name}?(y/n): ").lower().strip()

                if confirmation_prompt == "y":
                    students.remove(name)
                    update_students(students)
                    print(f"{Fore.GREEN}{name.title()} has been successfully deleted")

                elif confirmation_prompt == "n":
                    pass

                else:
                    print("Invalid choice, please choose between y or n")

            else:
                print("Student couldn't be found.")


def exit_program():
    while True:
        choice = input("Are you sure that you want to end the program?(y/n): ").lower().strip()
        if choice == "y":
            print("Ending program...")
            sys.exit()

        elif choice == "n":
            break
        
        else:
            print("Invalid choice, please choose bewteen y or n.")

def main():
    students = load_students()
    while True:
        print(f"\n{Fore.MAGENTA}STUDENT PROGRAM")
        print("1. View students")
        print("2. Add students")
        print("3. Delete Students")
        print("4. Exit program")

        choice = input("What do you want to do?: ")
        if choice == "1":
            view_students(students)
        elif choice == "2":
            add_students(students)
        elif choice == "3":
            delete_student(students)
        elif choice == "4":
            exit_program()
        else:
            print(f"{Fore.RED}Invalid input. Please choose from 1-4.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Keyboard interrupt(CRTL + C), ending program...")