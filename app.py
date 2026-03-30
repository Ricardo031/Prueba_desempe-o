"""
Sistema de Gestión de Estudiantes con Persistencia de Datos
"""

import services
import archive

students = {}

option = None

while option != 0:
    try:
        print("\033[32mWelcome to the students manager system.\033[0m")
        print()
        print(
            "Add student (1) \nview students (2) \nsearch student (3) \nUpdate student (4) \ndelete student (5) \nLoad CSV (6) \nexit (0)"
        )
        option = input("Enter your option: ")
        if option == "0":
            break
        elif option == "1":
            name = input(f"Enter student name : ").strip()
            try:
                age = int(input(f"Enter student age : "))
            except ValueError:
                print("\033[1;31mInvalid age. Please enter a valid number.\033[0m")
                continue
            if age <= 0:
                print("\033[1;31mInvalid age. Please enter a positive number.\033[0m")
                continue
            try:
                course = int(input(f"Enter the course the student. (1-4): "))

            except ValueError:
                print("\033[1;31mInvalid course. Please enter a valid number.\033[0m")
                continue
            if course <= 0:
                print(
                    "\033[1;31mInvalid course. Please enter a positive integer.\033[0m"
                )
                continue
            if course > 4:
                print(
                    "\033[1;31mInvalid course. Please enter a number betwen 1-4.\033[0m"
                )
                continue
            else:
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
            services.if_not_list(students)
            name = input("Enter Student name: ").strip()
            if name in students:
                print(f"\033[1;34mStudent '{name}' found.\033[0m")
                try:
                    new_age = int(input("Enter new Age: "))
                except ValueError:
                    print("\033[1;31mInvalid age. Please enter a valid number.\033[0m")
                    continue
                if new_age <= 0:
                    print(
                        "\033[1;31mInvalid age. Please enter a positive number.\033[0m"
                    )
                    continue
                try:
                    new_course = int(input("Enter new Course: "))
                except ValueError:
                    print(
                        "\033[1;31mInvalid course. Please enter a valid number.\033[0m"
                    )
                    continue
                if new_course <= 0:
                    print(
                        "\033[1;31mInvalid course. Please enter a positive integer.\033[0m"
                    )
                    continue

                new_state = input("Enter new state (active or deactivated): ")
                while new_state != "active" or new_state != "deactived":
                    if new_state == "active":
                        new_state = True
                        break  # creo que no es necesario esto...
                    elif new_state == "deactived":
                        new_state = False
                        break
                    else:
                        print("Optio invalite, please you white active or deactivated")
                        new_state = input("Enter new state (active or deactivated): ")
                        continue
                else:
                    print(
                        f"\033[1;31mName '{name}' not found or does not exist.\033[0m"
                    )
                    continue
                services.update_product(students, name, new_age, new_course, new_state)

        elif option == "5":
            if not students:
                print("\033[1;31mthere is not any student in the list.\033[0m")
                print("----------------------------------------")
                continue
            name = input("Enter Student name: ").strip()
            services.delete_student(students, name)

    except:
        print("Value invalited, please choose u option valite")

    archive.save_csv(students)
