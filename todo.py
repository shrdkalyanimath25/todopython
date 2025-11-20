tasks = []

def show_menu():
    print("\n=== TO-DO LIST APP ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Exit")

def add_task():
    task = input("Enter task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nYour Tasks:")
    for idx, t in enumerate(tasks):
        status = "✔ Completed" if t["completed"] else "❗ Pending"
        print(f"{idx+1}. {t['task']} - {status}")

def complete_task():
    view_tasks()
    if not tasks:
        return
    task_no = int(input("Enter task number to mark completed: "))
    if 1 <= task_no <= len(tasks):
        tasks[task_no-1]["completed"] = True
        print("Task marked as completed!")
    else:
        print("Invalid task number.")

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
