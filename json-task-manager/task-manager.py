
import json
import os

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(tasks):
    task = input("ENTER TASK: ").strip()

    if not task:
        print("TASK CANNOT BE EMPTY!")
        return

    tasks.append(task)
    save_tasks(tasks)
    print("TASK ADDED SUCCESSFULLY!")


def view_tasks(tasks):
    if not tasks:
        print("NO TASK FOUND!")
    else:
        print("\n------- YOUR TASKS -------")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def delete_task(tasks):
    if not tasks:
        print("NO TASK FOUND!")
        return

    view_tasks(tasks)

    try:
        number = int(input("ENTER TASK NUMBER TO DELETE: "))
    except ValueError:
        print("PLEASE ENTER A VALID NUMBER!")
        return

    if number < 1 or number > len(tasks):
        print("TASK NUMBER DOES NOT EXIST!")
        return

    deleted_task = tasks.pop(number - 1)
    save_tasks(tasks)

    print(f"DELETED: {deleted_task}")


def main():
    tasks = load_tasks()

    while True:
        print("\n------- TASK MANAGER -------")
        print("1. ADD TASK")
        print("2. DELETE TASK")
        print("3. VIEW TASKS")
        print("4. EXIT")

        choice = input("ENTER YOUR CHOICE: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            delete_task(tasks)

        elif choice == "3":
            view_tasks(tasks)

        elif choice == "4":
            print("GOODBYE!")
            break

        else:
            print("INVALID CHOICE!")


main()
