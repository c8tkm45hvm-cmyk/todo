tasks = []

def show_menu():
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Choose (1-5): ").strip()

    if choice == "1":
        title = input("Task title: ").strip()
        if title:
            tasks.append({"title": title, "done": False})
            print("Added.")
    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        for i, task in enumerate(tasks, 1):
            status = "✓" if task["done"] else " "
            print(f"{i}. [{status}] {task['title']}")
    elif choice == "3":
        idx = int(input("Task number: ")) - 1
        if 0 <= idx < len(tasks):
            tasks[idx]["done"] = True
            print("Marked as done.")
    elif choice == "4":
        idx = int(input("Task number: ")) - 1
        if 0 <= idx < len(tasks):
            removed = tasks.pop(idx)
            print(f"Deleted: {removed['title']}")
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
