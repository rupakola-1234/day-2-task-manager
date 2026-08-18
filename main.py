from task_manager import TaskManager

manager = TaskManager()

while True:
    print("\n1. Add task")
    print("2. List tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Task title: ")
        manager.add_task(title)
        print("Task added.")

    elif choice == "2":
        if not manager.list_tasks():
            print("No tasks yet.")
        for task in manager.list_tasks():
            print(task)

    elif choice == "3":
        task_id = int(input("Task id: "))
        if manager.complete_task(task_id):
            print("Task completed.")
        else:
            print("Task not found.")

    elif choice == "4":
        task_id = int(input("Task id: "))
        if manager.delete_task(task_id):
            print("Task deleted.")
        else:
            print("Task not found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")