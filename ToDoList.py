tasks = []  # main list to store tasks

# -------- Functions --------

def load_tasks():
    """Load tasks from file into main tasks list."""
    global tasks
    try:
        with open("your_tasks.txt", "r") as f:
            tasks = f.read().splitlines()
        print("Tasks loaded successfully.")
    except FileNotFoundError:
        tasks = []
        print("No saved tasks found. Starting with an empty list.")

def save_tasks():
    """Save current tasks to file."""
    if len(tasks) == 0:
        print("There are no tasks in the list to save.")
        return
    with open("your_tasks.txt", "w") as f:
        f.write("\n".join(tasks))
    print("Your tasks were saved successfully to the file.")

def add_task():
    name = input("Enter the name of the task: ").strip()
    if name == "":
        print("Task cannot be empty!")
    else:
        tasks.append(name)
        print("Task added successfully!")
        save_tasks()  # auto-save

def display_tasks():
    if len(tasks) == 0:
        print("You have not added any task yet.")
    else:
        print("Your current tasks are:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def delete_task():
    if len(tasks) == 0:
        print("There is no task to delete.")
    else:
        display_tasks()
        try:
            num = int(input("Enter the task number you want to remove: ").strip())
            if 1 <= num <= len(tasks):
                removed_task = tasks.pop(num - 1)
                print(f"The task '{removed_task}' has been removed successfully!")
                save_tasks()  # auto-save
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number!")

def mark_done_task():
    if len(tasks) == 0:
        print("No tasks to mark as done!")
        return
    display_tasks()
    try:
        num = int(input("Enter the task number that is done: ").strip())
        if 1 <= num <= len(tasks):
            if "✔" not in tasks[num - 1]:
                tasks[num - 1] += " ✔"
                print(f"Task '{tasks[num - 1]}' marked as done!")
                save_tasks()  # auto-save
            else:
                print("This task is already marked as done!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")

# -------- Main Program --------

# Load tasks at program start
load_tasks()

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Mark Task Done")
    print("5. Save Tasks")
    print("6. Load Tasks")
    print("7. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        display_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        mark_done_task()
    elif choice == "5":
        save_tasks()
    elif choice == "6":
        load_tasks()
    elif choice == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")
