TASKS_FILE = "tasks.txt"

def load_tasks():
    try:
        with open(TASKS_FILE, "r") as f:
            tasks = [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        tasks = []
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task(task):
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task added: {task}")

def remove_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"❌ Task removed: {removed}")
    else:
        print("⚠ Invalid task number.")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("📂 No tasks found.")
    else:
        print("\n📌 Your To-Do List:")
        for i, task in enumerate(tasks):
            print(f"{i}. {task}")

def main():
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            view_tasks()
        elif choice == "2":
            task = input("Enter new task: ")
            add_task(task)
        elif choice == "3":
            view_tasks()
            try:
                index = int(input("Enter task number to remove: "))
                remove_task(index)
            except ValueError:
                print("⚠ Please enter a valid number.")
        elif choice == "4":
            print("👋 Exiting... Your tasks are saved.")
            break
        else:
            print("⚠ Invalid choice! Please select again.")

if __name__ == "__main__":
    main()
