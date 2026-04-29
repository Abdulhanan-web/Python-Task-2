import json
import os
import re
import hashlib
import getpass

# ==========================================
# MULTI USER AUTHENTICATION SYSTEM (JSON)
# Updated Reset Password:
# Requires OLD PASSWORD first
# ==========================================

FILE_NAME = "users.json"
MAX_LOGIN_ATTEMPTS = 3


# ==========================================
# FILE FUNCTIONS
# ==========================================
def load_users():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []


def save_users(users):
    with open(FILE_NAME, "w") as file:
        json.dump(users, file, indent=4)


# ==========================================
# SECURITY
# ==========================================
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ==========================================
# VALIDATION
# ==========================================
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)


def validate_password(password):
    if len(password) < 8:
        return "Password must be at least 8 characters."

    if not re.search(r"[A-Z]", password):
        return "Password must contain uppercase letter."

    if not re.search(r"[a-z]", password):
        return "Password must contain lowercase letter."

    if not re.search(r"\d", password):
        return "Password must contain number."

    if not re.search(r"[!@#$%^&*()_+=\-{}[\]:;<>,.?/]", password):
        return "Password must contain special character."

    return None


# ==========================================
# REGISTER
# ==========================================
def register(users):
    print("\n========== REGISTER ==========")

    username = input("Enter Username: ").strip()
    email = input("Enter Email: ").strip()
    password = getpass.getpass("Enter Password: ")

    if username == "" or email == "" or password == "":
        print("❌ All fields required.")
        return

    for user in users:
        if user["username"] == username:
            print("❌ Username already exists.")
            return

        if user["email"] == email:
            print("❌ Email already registered.")
            return

    if not validate_email(email):
        print("❌ Invalid email.")
        return

    error = validate_password(password)
    if error:
        print("❌", error)
        return

    users.append({
        "username": username,
        "email": email,
        "password": hash_password(password),
        "role": "User"
    })

    save_users(users)
    print("✅ Registration Successful!")


# ==========================================
# LOGIN
# ==========================================
def login(users):
    print("\n========== LOGIN ==========")

    login_input = input("Enter Username or Email: ").strip()

    found_user = None

    for user in users:
        if user["username"] == login_input or user["email"] == login_input:
            found_user = user
            break

    if found_user is None:
        print("❌ User does not exist.")
        return

    attempts = 0

    while attempts < MAX_LOGIN_ATTEMPTS:
        password = getpass.getpass("Enter Password: ")

        if hash_password(password) == found_user["password"]:
            print(f"✅ Welcome {found_user['username']}")
            return
        else:
            attempts += 1
            print("❌ Incorrect Password.")

    print("❌ Too many attempts.")


# ==========================================
# RESET PASSWORD (UPDATED)
# Must Require Old Password
# ==========================================
def reset_password(users):
    print("\n========== RESET PASSWORD ==========")

    username = input("Enter Username: ").strip()

    for user in users:
        if user["username"] == username:

            # OLD PASSWORD REQUIRED
            old_password = getpass.getpass("Enter Old Password: ")

            if hash_password(old_password) != user["password"]:
                print("❌ Old password is incorrect.")
                return

            # NEW PASSWORD
            new_password = getpass.getpass("Enter New Password: ")

            error = validate_password(new_password)
            if error:
                print("❌", error)
                return

            # Confirm Password
            confirm = getpass.getpass("Confirm New Password: ")

            if new_password != confirm:
                print("❌ Password confirmation does not match.")
                return

            # Prevent same password reuse
            if hash_password(new_password) == user["password"]:
                print("❌ New password cannot be same as old password.")
                return

            user["password"] = hash_password(new_password)
            save_users(users)

            print("✅ Password Changed Successfully!")
            return

    print("❌ User not found.")


# ==========================================
# DELETE ACCOUNT
# ==========================================
def delete_account(users):
    print("\n========== DELETE ACCOUNT ==========")

    username = input("Enter Username: ").strip()
    password = getpass.getpass("Enter Password: ")

    for user in users:
        if user["username"] == username:

            if user["password"] == hash_password(password):
                users.remove(user)
                save_users(users)
                print("✅ Account Deleted.")
                return
            else:
                print("❌ Incorrect Password.")
                return

    print("❌ User not found.")


# ==========================================
# MENU
# ==========================================
def menu():
    users = load_users()

    while True:
        print("\n================================")
        print("     MULTI USER AUTH SYSTEM")
        print("================================")
        print("1. Register")
        print("2. Login")
        print("3. Reset Password")
        print("4. Delete Account")
        print("5. Exit")

        choice = input("Enter Choice: ").strip()

        try:
            if choice == "1":
                register(users)

            elif choice == "2":
                login(users)

            elif choice == "3":
                reset_password(users)

            elif choice == "4":
                delete_account(users)

            elif choice == "5":
                print("👋 Goodbye!")
                break

            else:
                print("❌ Invalid choice.")

        except Exception as e:
            print("❌ Error:", e)


# ==========================================
# RUN
# ==========================================
menu()