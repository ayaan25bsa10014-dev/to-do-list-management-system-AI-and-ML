import os
filename="task.txt"
tasks=[]
status=[]

if os.path.exists(filename):
    with open(filename,"r") as file:
        for l in file:
            l=l.strip()
            if not l:
                continue
            if "," in l:
                s,t = l.split(",",1)
                try:
                    s = int(s)
                except ValueError:
                    s = 2
            else:
                t = l
                s = 2
            tasks.append(t)
            status.append(s)

def save_file():
    with open(filename,"w") as file:
        for s,t in zip(status, tasks):
            file.write(f"{s},{t}\n")

while True:
    print("---TO_DO_LIST---")
    print("1. add task")
    print("2. view task")
    print("3. delete a task")
    print("4. edit a task")
    print("5. change task status(1 for completed),(2 for not completed)")
    print("6. search a task")
    print("7. exit")

    c = input("enter your choice: ")

    if c == "1":
        t = input("enter task: ").strip()
        if t == "":
            print("task cannot be empty")
        else:
            tasks.append(t)
            status.append(2)
            save_file()
            print("task added sucessfully.")

    elif c == "2":
        if len(tasks) == 0:
            print("no task has been added")
        else:
            print("your tasks:")
            for i in range(len(tasks)):
                print(f"{i+1}. ({status[i]}) {tasks[i]}")

    elif c == "3":
        if len(tasks) == 0:
            print("there is nothing to delete.")
        else:
            print("select the number of task which you want to delete")
            for i in range(len(tasks)):
                print(f"{i+1}. ({status[i]}) {tasks[i]}")
            try:
                n = int(input("task number is: "))
                if 1 <= n <= len(tasks):
                    deleted_task = tasks.pop(n-1)
                    deleted_status = status.pop(n-1)
                    save_file()
                    print(f"deleted: ({deleted_status}) {deleted_task}")
                else:
                    print("invalid number, please write another number.")
            except ValueError:
                print("please enter a valid number.")

    elif c == "4":
        if len(tasks) == 0:
            print("no task to edit.")
        else:
            print("select the number of task which you want to edit")
            for i in range(len(tasks)):
                print(f"{i+1}. ({status[i]}) {tasks[i]}")
            try:
                n = int(input("task number is: "))
                if 1 <= n <= len(tasks):
                    print("current task:", tasks[n-1])
                    new_t = input("enter new task: ").strip()
                    if new_t == "":
                        print("task cannot be empty")
                    else:
                        tasks[n-1] = new_t
                        save_file()
                        print("task updated sucessfully.")
                else:
                    print("invalid number, please write another number.")
            except ValueError:
                print("please enter a valid number.")

    elif c == "5":
        if len(tasks) == 0:
            print("no task to change status.")
        else:
            print("select the number of task whose status you want to change")
            for i in range(len(tasks)):
                print(f"{i+1}. ({status[i]}) {tasks[i]}")
            try:
                n = int(input("task number is: "))
                if 1 <= n <= len(tasks):
                    try:
                        new_s = int(input("enter new status (1 for completed, 2 for not completed): "))
                        if new_s == 1 or new_s == 2:
                            status[n-1] = new_s
                            save_file()
                            print("status updated sucessfully.")
                        else:
                            print("status must be 1 or 2.")
                    except ValueError:
                        print("please enter 1 or 2.")
                else:
                    print("invalid number, please write another number.")
            except ValueError:
                print("please enter a valid number.")

    elif c == "6":
        if len(tasks) == 0:
            print("no task to search.")
        else:
            key = input("enter keyword to search: ").strip().lower()
            if key == "":
                print("keyword cannot be empty.")
            else:
                print("matching tasks:")
                found = False
                for i in range(len(tasks)):
                    if key in tasks[i].lower():
                        print(f"{i+1}. ({status[i]}) {tasks[i]}")
                        found = True
                if not found:
                    print("no matching tasks found.")

    elif c == "7":
        print("exited program, thanks for visiting our code")
        break

    else:
        print("invalid choice. please try again")

    cont = input("\nDo you want to continue? (yes/no): ").lower()
    if cont != "yes":
        print("Exiting program.")
        break
