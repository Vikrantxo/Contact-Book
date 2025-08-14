# 📖 Command-Line Contact Book in Python

A simple yet powerful command-line contact book application built with Python. This project is a core part of my programming internship, designed to practice fundamental data structures, user input handling, and application logic.

---

## ✨ Features

This application allows users to perform essential contact management operations:

- **➕ Add New Contact:** Easily add a new person with their name, phone number, and email address.
- **👀 View All Contacts:** Display a clean, formatted list of all saved contacts.
- **🔍 Fuzzy Search for a Contact:** Find a contact even if you only remember part of their name. The search is case-insensitive.
- **❌ Delete a Contact:** Remove a contact from your address book.

---

## 🚀 How to Run

1.  Ensure you have Python installed on your system.
2.  Clone this repository or download the `main.py` file.
3.  Open your terminal or command prompt and navigate to the project directory.
4.  Run the application with the following command:
    ```bash
    python main.py
    ```
5.  Follow the on-screen menu to manage your contacts!

---

## 🧠 Key Learnings & Concepts Applied

This project was a fantastic exercise in applying core Python concepts to build a real, functional application.

### 1. **Data Structures: The Power of Lists & Dictionaries**

The entire application is built around a **list of dictionaries**.

- `phonebook = []` - A single list acts as the main container for the entire address book.
- `{'Name': ..., 'Phone': ..., 'email': ...}` - Each contact is a dictionary, which is perfect for storing structured data with clear labels (keys).

### 2. **Modular Code with Functions**

Instead of writing all the code in one place, the logic was separated into distinct functions (`add_contact`, `view_contacts`, `search_contact`, `delete_contact`). This made the code:

- ✅ **Easier to Read:** I know exactly where to look for the "add" logic or the "delete" logic.
- ✅ **Easier to Debug:** If there's a bug in the search feature, I only need to check the `search_contact` function.
- ✅ **Reusable:** The same functions are called repeatedly from the main menu loop.

### 3. **Variable Scope: The Global `phonebook`**

One of the most critical lessons was understanding **variable scope**. I learned that the `phonebook` list had to be defined **globally** (outside any function). If it were defined inside a function, it would be reset every time the function was called, erasing all my contacts!

### 4. **Robust User Interaction**

- **User-Friendly Menu:** A `while True` loop creates a persistent menu that allows the user to perform multiple actions without restarting the script.
- **Input Handling:** Storing phone numbers as strings (`str`) instead of integers (`int`) prevents the program from crashing if the user enters characters like `+` or `-`.
- **Fuzzy Search Logic:** Implementing a user-friendly search was a key goal. I achieved this by:
  - Using the `.lower()` method on both the search query and the contact's name to make the search case-insensitive.
  - Using the `in` operator to check for substrings, allowing a partial match to return a result.

### 5. **Conditional Logic and Control Flow**

- An `if/elif/else` block was used to navigate the main menu based on user choice.
- A "flag" variable (`found_contact`) was used in the delete and search functions to track whether a match was found, allowing for a single, clean "Not Found" message after the loop finishes.
- The `break` keyword was essential for exiting the main loop and for stopping a search once a match was found (in the delete function).

---

## 🛠️ Future Improvements

- **💾 Save to File:** Implement functionality to save the contacts to a file (like `.json` or `.csv`) so they persist even after the program closes.
- **✏️ Edit Contact:** Add a feature to edit an existing contact's details.
- **Error Handling:** Add more robust `try-except` blocks to handle any potential user input errors gracefully.
