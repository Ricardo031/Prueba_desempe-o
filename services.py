# * Funcionalidades
def id_generate(dictionary):
    if dictionary:
        return max(details['id'] for details in dictionary.values()) + 1
        # el error que estaba es que el id intentaba sumar 1 si la clave era un numero. pero yo tenia como clave el nombre del estudiante. por ende no se puede sumar un string a un numero
    else:
        return 1


# def if_not_list(students):
#     if not students:
#         print("\033[1;31mthere is not any student in the list.\033[0m")
#         print("----------------------------------------")
#         return


# *. Register students
def add_students(students, name, age, course, state=True):
    """
    Add a new students to the list
    """
    if name in students:
        print(f"The student '{name}' already exists. ")
    else:
        if state == True:
            state = str("Active")
        elif state == False:
            state = str("deactivated")
        student_id = id_generate(students)
        student = {
            "id": student_id,
            "age": age,
            "course": course,
            "state": state,
        }
        students[name] = student
        print(f"\033[1;32mStudent '{name}' added successfully.\033[0m")
        print("-----------------------------------------------")


def show_students(students):
    """
    it can viev the list students
    """
    if not students:
        print("\033[1;31mThe list is empty.\033[0m")
    else:
        print(f"\033[1;34mCurrent students:\033[0m")
        #ya solo quite la conversion y mantengo la conversion en el actualizar y agregar
        for name, details in students.items():
            print(
                f"Id: {details['id']} | Name: {name} | Age: {details['age']} | Course: {details['course']} | State: {details['state']}"
            )
        print("\033[93m -----------------------------------\033[00m")


def search_student(students, name):
    """
    Busca un estudiante por nombre y permite búsquedas sucesivas.
    """
    while True:
        if name in students:
            current_student = students[name]  # 's' es solo una referencia corta para no escribir students[name] todo el tiempo
            print(f"\n\033[1;34mStudent found.\033[0m")
            print(f"Id: {current_student['id']}\nName: {name}\nAge: {current_student['age']}\nCourse: {current_student['course']}\nState: {current_student['state']}")
            return  # Salimos de la función al encontrarlo
            
        elif name == "":
            print("\nInvalid input. Please enter a valid student name.")
        else:
            print(f"\n\033[1;31mStudent '{name}' not found or does not exist.\033[0m")

        name = input("Do you want to try searching for another student? (Enter name or 'exit' to leave): ").strip()
        if name.lower() == 'exit':
            break


def update_product(students, name, new_age=None, new_course=None, new_state=None):
    """ """
    if name in students:
        if (new_age is not None):  
            students[name]["age"] = new_age
            print(f"Age of '{name}' update to {new_age}")
        if new_course is not None:
            students[name]["course"] = new_course
            print(f"Course of '{name}' update to {new_course}")
        if new_state is not None:
            # Convertimos el estado a texto para mantener consistencia con add_students
            if new_state == "active" or new_state is True:
                new_state = "Active"
            elif new_state == "deactivated" or new_state is False:
                new_state = "deactivated"
            # ya aqui hago las conversiones correspondientes por si necesita mostrar el estado en la lista
            students[name]["state"] = new_state
            print(f"State of '{name}' updated to {new_state}")
    else:
        print(f"\033[1;31mStudent '{name}' not found or does not exist.\033[0m")


def delete_student(students, name):
    """ """
    if name in students:
        print(f"\033[1;34mStudent found.\033[0m")
        del students[name]
        print(f"Student '{name}' deleted successfully")
        print("--------------------------------------------")
    else:
        print(f"\033[1;31mStudent '{name}' not found or does not exist.\033[0m")
