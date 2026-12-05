import json
import os

FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show_menu():
    print()
    print("1. Add a task")
    print("2. List tasks")
    print("3. Mark a task as done")
    print("4. Delete a task")
    print("5. Quit")


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if title == "":
        print("Task title cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added.")


def list_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks yet.")
        return
    for number, task in enumerate(tasks, start=1):
        if task["done"]:
            mark = "x"
        else:
            mark = " "
        print(f"{number}. [{mark}] {task['title']}")


def ask_for_number(tasks, action):
    if len(tasks) == 0:
        print("No tasks yet.")
        return None
    list_tasks(tasks)
    text = input(f"Enter the number of the task to {action}: ").strip()
    if not text.isdigit():
        print("Please type a number.")
        return None
    number = int(text)
    if number < 1 or number > len(tasks):
        print("There is no task with that number.")
        return None
    return number


def complete_task(tasks):
    number = ask_for_number(tasks, "complete")
    if number is None:
        return
    tasks[number - 1]["done"] = True
    save_tasks(tasks)
    print("Task marked as done.")


def delete_task(tasks):
    number = ask_for_number(tasks, "delete")
    if number is None:
        return
    removed = tasks.pop(number - 1)
    save_tasks(tasks)
    print(f"Deleted: {removed['title']}")


def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please type a number from 1 to 5.")


main()