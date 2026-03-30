# * Funcionalidades
def id_generate(dictionary):
    if dictionary:
        return max(dictionary.keys()) + 1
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
        # if students[name]["state"] == True:
        #     students[name]["state"] = str("Active")
        # elif students[name]["state"] == False:
        #     students[name]["state"] = str("deactivated")
        print("\033[1;34mCurrent students:\033[0m")
        for name, details in students.items():
            print(
                f"Id: {details['id']} | Name: {name} | Age: {details['age']} | Course: {details['course']} | State: {details['state']}"
            )
        print("\033[93m -----------------------------------\033[00m")


def search_student(students, name):
    """
    #?Args:
    """
    current_name = name
    while True:

        if current_name in students:
            print(f"\n \033[1;34mStudent found.\033[0m")
            print(
                f"Id: {students[current_name]['id']}\nName: {current_name}\nAge: {students[current_name]['age']} \nCourse: {students[current_name]['course']} \nState: {students[current_name]['state']}"
            )
            return f"34mSuccess. if you want to continue searching, press '3'."
        elif current_name == "":
            print("\nInvalid input. Please enter a valid student current_name.")
        else:
            print(
                f"\n \033[1;31mStudent '{current_name}' not found or does not exist.\033[0m"
            )

        leave = input(
            "Do you want to try searching for another student? (Enter new current_name or 'exit' to leave): "
        ).strip()

        if leave.lower() == "exit":
            return f"\033[1;34mSearch for '{current_name}' completed.\033[0m"

        current_name = leave


def update_product(students, name, new_age=None, new_course=None, new_state=None):
    """ """
    if name in students:
        if (
            new_age is not None
        ):  # osea si ya se coloca un valor al new age que haga esto
            students[name]["age"] = new_age
            print(f"Age of '{name}' update to {new_age}")
        if new_course is not None:
            students[name]["course"] = new_course
            print(f"Course of '{name}' update to {new_course}")
        if new_state is not None:
            students[name]["state"] = new_state
            print(f"State of '{name}' update to {new_state}")
    else:
        print(f"\033[1;31mStudent '{name}' not found or does not exist.\033[0m")


def delete_student(students, name):
    """ """
    if name in students:
        print(f"\033[1;34mStudent found.\033[0m")
        del students[name]
        print(f"Student '{name} deteted successfully'")
        print("--------------------------------------------")
    else:
        print(f"\033[1;31mStudent '{name}' not found or does not exist.\033[0m")
