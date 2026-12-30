
tasks = []

while True:
    print("\n===== BETTER TODO APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append([task, False])
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for index, task in enumerate(tasks):
                status = "Completed" if task[1] else "Pending"
                print(index + 1, task[0], "-", status)

    elif choice == "3":
        for index, task in enumerate(tasks):
            print(index + 1, task[0])

        task_number = int(input("Enter task number: "))

        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1][1] = True
            print("Task completed!")
        else:
            print("Invalid task number.")

    elif choice == "4":
        for index, task in enumerate(tasks):
            print(index + 1, task[0])

        task_number = int(input("Enter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            tasks.pop(task_number - 1)
            print("Task deleted!")
        else:
            print("Invalid task number.")

    elif choice == "5":
        print("Thank you for using Todo App!")
        break

    else:
        print("Invalid choice. Try again.")
