x = True
Tasks = []
while x:


    print("")
    print("InTo-Do List Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark task as done")
    print("4. Quit")

    choice = input("Enter your choice(1-4): ")

    if choice == "1":
        Tasks.append({"task":input("Enter Task Name: "),"done":False})

    elif choice == "2":
        for t in Tasks:
            print(t)

    elif choice == "3":
        num = int(input("Enter the index of the task to be done: "))
        Tasks[num]["done"] = True

    elif choice == "4":
        x = False

