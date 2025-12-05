# to-do-list-management-system-AI-and-ML
📌 **To-Do List Program in Python**

This is a simple console-based To-Do List program written in Python.

It lets you add tasks, view tasks, delete tasks, edit tasks, search tasks, and also update the status of tasks.

The program saves all your tasks in a text file called **task.txt**, so your work stays even after closing the program.

---

📂 **File System Used**

The program reads and writes data from a file called:

`task.txt`

Each line in the file contains:

`status,tasktext`

Where:
1 → task is done
2 → task is incomplete

---

🚀 **Features**

➕ **Add Task**
You can add a new task.
Every new task automatically gets the status **2** (not completed).

📋 **View Tasks**
Shows all tasks with their current status.

Example:

1. (2) clean room
2. (1) homework

🗑️ **Delete Task**
You can remove any task by selecting its number.

✏️ **Edit Task**
You can modify the text of a task you added earlier.

🔄 **Change Task Status**
You can change a task’s status:
1 → done
2 → not finished
This helps track progress effectively.

🔍 **Search Task**
Type in a keyword to find any task.
If the word exists in a task, matching results will appear.

❌ **Exit Program**
The program says goodbye and stops running.

---

💾 **How Data is Saved**

Each time you:

* Add a task
* Delete a task
* Edit a task
* Change the status

The program automatically updates the **task.txt** file.

Format inside the file:

```
1,homework
2,clean the desk
```

---

🛠️ **How the Program Works**

When the program starts, it checks if **task.txt** exists.

If it does, it loads all tasks and their statuses into two lists:

```
tasks[]
status[]
```

A menu appears repeatedly until you choose to exit.
The program performs the selected operation based on your input, and all updates are saved back to **task.txt**.

---

🖥️ **Requirements**

* Python 3.x
* No external libraries required
* Works in VS Code, IDLE, or any terminal

---

🎉 **Enjoy Using Your To-Do List!**

Or turning it into a real GUI app
