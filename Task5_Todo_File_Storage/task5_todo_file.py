import json
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(FOLDER, "tasks.json")
tasks = []


def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Update task")
    print("4. Mark task as done")
    print("5. Delete task")
    print("6. Exit")


def save_tasks():
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError as error:
        print(f"Could not save tasks: {error}")


def load_tasks():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except ValueError:   # damaged file content
        os.replace(FILENAME, FILENAME + ".bak")   # keep a backup
        print("Task file is damaged. Backup made, starting empty.")
        return []
    except OSError as error:
        print(f"Could not load tasks: {error}")
        raise SystemExit(1)   # stop, so the file isn't overwritten


def view_tasks():
    if not tasks:
        print("\nNo tasks yet. Add one!")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else " "
        print(f"{number}. [{status}] {task['title']}")


def add_task():
    title = input("Enter the task: ").strip()
    if title == "":
        print("Task cannot be empty.")
        return

    tasks.append({"title": title, "done": False})
    save_tasks()
    print(f"Added: {title}")


def ask_task_number():
    """Return the list index, or None if invalid."""
    if not tasks:
        print("\nNo tasks yet.")
        return None

    view_tasks()
    answer = input("Enter task number: ").strip()

    if not answer.isdecimal():
        print("Please enter a number.")
        return None

    number = int(answer)
    if number < 1 or number > len(tasks):
        print(f"Choose a number between 1 and {len(tasks)}.")
        return None

    return number - 1


def update_task():
    index = ask_task_number()
    if index is None:
        return

    title = input("Enter the new title: ").strip()
    if title == "":
        print("Task cannot be empty.")
        return

    tasks[index]["title"] = title
    save_tasks()
    print("Task updated!")


def mark_done():
    index = ask_task_number()
    if index is None:
        return

    tasks[index]["done"] = True
    save_tasks()
    print(f"Marked as done: {tasks[index]['title']}")


def delete_task():
    index = ask_task_number()
    if index is None:
        return

    removed = tasks.pop(index)
    save_tasks()
    print(f"Deleted: {removed['title']}")


tasks = load_tasks()

while True:
    show_menu()
    choice = input("Choose an option (1-6): ").strip()

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        mark_done()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")