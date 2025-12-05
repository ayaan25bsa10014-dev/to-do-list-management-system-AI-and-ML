# ✅ TO-DO LIST PROGRAM (Python)

## 📌 Statement / Purpose

This is a simple **command-line To-Do List Manager** written in Python.
It allows users to **add, view, edit, delete, search**, and **update the status** of tasks — all from the terminal.

All your tasks are safely stored in a text file called **task.txt**, so even after you close the program, they’re still there when you come back later.

---

## ✅ What This Program Does

### 🗂️ 1. Loads Existing Tasks

* Checks if `task.txt` already exists.
* If yes, it loads all the saved tasks and their statuses into memory (two lists).
* Each task line follows the format:
  `status,tasktext`
  where
  **1 → completed** and **2 → not completed**.

---

### 🆕 2. Adds New Tasks

* Prompts the user to enter a task.
* Automatically gives it a default status of **2 (not completed)**.
* Saves the task into both the list and the `task.txt` file for permanent storage.

---

### 👀 3. Views All Tasks

* Displays all tasks in a **neat numbered list** with their current status beside them.
* Shows a friendly message if there are no tasks saved yet.

Example:

```
1. (2) clean the desk
2. (1) finish homework
```

---

### ✏️ 4. Edits a Task

* Lets the user modify the text of any existing task.
* Updates both the in-memory list and the saved file.

---

### 🔄 5. Changes Task Status

* Allows users to update whether a task is **completed (1)** or **not completed (2)**.
* Helps track progress more effectively.

---

### 🔍 6. Searches for a Task

* Prompts the user to enter a keyword.
* Displays all tasks that match or contain that keyword.

---

### ❌ 7. Deletes a Task

* Lets the user select a task number to remove.
* Deletes it from the list and updates `task.txt` automatically.

---

### 🚪 8. Exits the Program

* Users can quit the program anytime.
* After most actions, the program politely asks if you’d like to continue or exit.

---

## 🧠 Concepts Used

* **File Handling** → (read, write, append)
* **Lists** → to store tasks and statuses
* **Loops** → (while True) for continuous menu display
* **Conditional Statements** → (if-elif-else) for choices
* **User Input Handling** → for smooth interaction

---

## 📂 File Used

**task.txt**

* Stores all tasks and their completion status permanently.
* Automatically created if it doesn’t exist already.
* Updated after every add, edit, delete, or status change action.

---

## ⚠️ Known Issues

* Minor spacing and newline inconsistencies (`\\n` formatting).
* Search is case-sensitive (optional improvement).
* Could use sorting or color-coded output for better clarity.

---

## 🎯 Conclusion

This upgraded To-Do List program serves as a **great beginner-to-intermediate Python project**, letting you practice:

* File handling and data persistence
* Menu-driven programming
* Basic CRUD (Create, Read, Update, Delete) operations
* Search and status update logic

It’s a simple yet practical tool — perfect for learning how real-world data storage and task management work in Python! 🐍✅

