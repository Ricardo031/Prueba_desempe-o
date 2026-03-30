"""
Sistema de Gestión de Estudiantes con Persistencia de Datos
"""

import services
import archive

students = archive.load_csv()

option = None

while option != "0":
    try:
        print("\033[32mWelcome to the students manager system.\033[0m")
        print()
        print(
            "Add student (1) \nview students (2) \nsearch student (3) \nUpdate student (4) \ndelete student (5) \nLoad CSV (6) \nexit (0)"
        )
        option = input("Enter your option: ").strip()
        if option == "0":
            break
        elif option == "1":
            try:
                count = int(input("Enter the number of students to add: "))
            except ValueError:
                print("\033[1;31mInvalid input. Please enter a valid number.\033[0m")
                continue
                
            if count <= 0:
                print("\033[1;31mInvalid number of students. Please enter a positive number.\033[0m")
                continue

            for i in range(count):
                print(f"\nRegistering student {i+1}/{count}")
                name = input(f"Enter student name {i+1}: ").strip()
                if name in students:
                    print(f"\033[1;31mThe student '{name}' already exists. skipping...\033[0m")
                    continue
                try:
                    age = int(input(f"Enter student age {i+1}: "))
                except ValueError:
                    print(f"\033[1;31mInvalid age. Please enter a valid number.\033[0m")
                    continue
                if age <= 0:
                    print(f"\033[1;31mInvalid age. Please enter a positive number.\033[0m")
                    continue
                try:
                    course = int(input(f"Enter the course the student {i+1} is in (1-4): "))        
                except ValueError:
                    print(f"\033[1;31mInvalid course. Please enter a valid number.\033[0m")
                    continue
                if course < 1 or course > 4:
                    print(f"\033[1;31mInvalid course. Please enter a number between 1-4.\033[0m")
                    continue
                
                services.add_students(students, name, age, course)

        elif option == "2":
            services.show_students(students)

        elif option == "3":
            if not students:
                print("\033[1;31mthere is not any student in the list.\033[0m")
                print("----------------------------------------")
                continue
            else:
                name = input("Enter Student name: ").strip()
                services.search_student(students, name)

        elif option == "4":
            if not students:
                print("\033[1;31mthere is not any student in the list.\033[0m")
                print("----------------------------------------")
                continue
            name = input("Enter Student name: ").strip()
            if name in students:
                print(f"\033[1;34mStudent '{name}' found.\033[0m")
                try:
                    new_age = int(input("Enter new Age: "))
                except ValueError:
                    print("\033[1;31mInvalid age. Please enter a valid number.\033[0m")
                    continue
                if new_age <= 0:
                    print(f"\033[1;31mInvalid age. Please enter a positive number.\033[0m")
                    continue
                try:
                    new_course = int(input("Enter new Course: "))
                except ValueError:
                    print(f"\033[1;31mInvalid course. Please enter a valid number.\033[0m")
                    continue
                if new_course < 1 or new_course > 4:
                    print(
                        f"\033[1;31mInvalid course. Please enter a number between 1-4.\033[0m"
                    )
                    continue

                new_state = input("Enter new state (active or deactivated): ").lower().strip()
                while new_state != "active" and new_state != "deactivated":
                    print("Invalid option, please write 'active' or 'deactivated'")
                    new_state = input("Enter new state (active or deactivated): ").lower().strip()
                
                new_state = True if new_state == "active" else False
                services.update_product(students, name, new_age, new_course, new_state)
            else:
                print(f"\033[1;31mName '{name}' not found or does not exist.\033[0m")

        elif option == "5":
            if not students:
                print("\033[1;31mthere is not any student in the list.\033[0m")
                print("----------------------------------------")
                continue
            name = input("Enter Student name: ").strip()
            services.delete_student(students, name)

        elif option == "6":
            students.update(archive.load_csv())

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    archive.save_csv(students)
