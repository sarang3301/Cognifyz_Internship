class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.done = False


tasks = []   # list that stores all tasks


def create_task():
    title = input("Title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    description = input("Description: ").strip()
    tasks.append(Task(title, description))
    print("Task added!")


def show_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for number, task in enumerate(tasks, start=1):
        status = "Done" if task.done else "Pending"
        print(f"{number}. [{status}] {task.title} - {task.description}")


def choose_task():
    show_tasks()
    if not tasks:
        return None
    try:
        number = int(input("Enter task number: "))
    except ValueError:
        print("Please enter a number.")
        return None
    if 1 <= number <= len(tasks):
        return number - 1
    print("Task not found.")
    return None


def update_task():
    index = choose_task()
    if index is None:
        return
    task = tasks[index]
    title = input("New title (Enter to keep): ").strip()
    description = input("New description (Enter to keep): ").strip()
    done = input("Is it done? (y/n, Enter to keep): ").strip().lower()
    if title:
        task.title = title
    if description:
        task.description = description
    if done in ("y", "n"):
        task.done = (done == "y")
    print("Task updated!")


def delete_task():
    index = choose_task()
    if index is None:
        return
    removed = tasks.pop(index)
    print(f"Deleted: {removed.title}")


while True:
    print("\n--- To-Do List ---")
    print("1. Add  2. View  3. Update  4. Delete  5. Exit")
    choice = input("Choose (1-5): ").strip()

    if choice == "1":
        create_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")