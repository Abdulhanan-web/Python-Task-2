# Multi User Authentication System (Python CLI)

## 📌 Project Overview
This project is a **Command Line Interface (CLI) Multi User Authentication System** developed in Python.  
It allows multiple users to register, login, reset passwords, delete accounts, and view registered users using **JSON file storage**.

The system uses **SHA-256 password hashing** to securely store passwords instead of plain text.

---

## 🚀 Features

### ✅ User Registration
- Create a new account using:
  - Username
  - Email
  - Password
- Prevent duplicate usernames
- Prevent duplicate emails
- Validate email format
- Enforce strong password rules

### ✅ User Login
- Login using:
  - Username OR Email
  - Password
- Case-sensitive authentication
- Maximum 3 login attempts

### ✅ Reset Password
- Requires:
  - Username
  - Old Password
  - New Password
  - Confirm Password

### ✅ Delete Account
- Requires:
  - Username
  - Password

### ✅ View Users
Displays all registered users in table format.

### ✅ Secure Storage
- Stores all data inside `users.json`
- Passwords stored in hashed format

---

# 🛠 Technologies Used

- Python 3.x
- JSON File Storage
- hashlib
- getpass
- regex

---

# 📂 Project Files

```bash
project_folder/
│── main.py
│── users.json
│── README.md