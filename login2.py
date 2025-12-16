import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector


def open_login():
    root.destroy()
    import login


def login(role):
    username = username_entry.get()
    password = password_entry.get()

    if not username or not password:
        messagebox.showerror("Input Error", "Username and Password cannot be empty!")
        return

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="jerry",
            database="eventmanagement"
        )
        cursor = conn.cursor()

        query = "SELECT role FROM login_details WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()

        if result:
            if result[0] == role:
                if role == "admin":
                    messagebox.showinfo("Success", "Welcome Admin!")
                    root.destroy()
                    try:
                        import admin_dash
                    except ImportError:
                        messagebox.showerror("Error", "The file admin_dash.py was not found!")
                elif role == "user":
                    messagebox.showinfo("Success", "Welcome User!")
                    root.destroy()
                    try:
                        import afterLoginUserDash
                    except ImportError:
                        messagebox.showerror("Error", "The file afterLoginUserDash.py was not found!")
            else:
                messagebox.showerror("Access Denied", f"You are not authorized as {role.capitalize()}!")
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password!")

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


root = tk.Tk()
root.geometry("1000x600")
root.title("Login Page")
root.configure(bg="#000000")

canvas = tk.Canvas(
    root,
    bg="#FFFFFF",
    height=600,
    width=1000,
    bd=0,
    highlightthickness=0,
    relief="ridge"
)
canvas.place(x=0, y=0)

canvas.create_rectangle(0, 0, 1920, 1080, fill="#0C0B0B", outline="")
canvas.create_rectangle(161, 56, 960, 540, fill="#E92C2C", outline="")
canvas.create_rectangle(50, 55, 484, 540, fill="#19FD00", outline="")
canvas.create_rectangle(516, 97, 916, 472, fill="#D9D9D9", outline="")

canvas.create_text(
    95, 96,
    anchor="nw",
    text="Know What's\nGoing On\nAround\nYou...",
    fill="#FF0000",
    font=("Alegreya MediumItalic", 64 * -1)
)

canvas.create_text(
    649, 127,
    anchor="nw",
    text="Login",
    fill="#000000",
    font=("Kalam Regular", 48 * -1)
)

signup_label = tk.Label(
    root,
    text="Don't have your account? Sign Up for free...",
    font=("Kalam Regular", 16 * -1),
    bg="#D9D9D9",
    fg="blue",
    cursor="hand2"
)
signup_label.place(x=560, y=189)
signup_label.bind("<Button-1>", lambda e: open_login())

canvas.create_text(
    563, 220,
    anchor="nw",
    text="Username",
    fill="#000000",
    font=("Kalam Regular", 14 * -1)
)

username_entry = tk.Entry(
    bd=0,
    bg="#D0B0B0",
    fg="#000716",
    highlightthickness=0
)
username_entry.place(
    x=563.0,
    y=236.0,
    width=306.0,
    height=49.0
)

canvas.create_text(
    563, 292,
    anchor="nw",
    text="Password",
    fill="#000000",
    font=("Kalam Regular", 14 * -1)
)

password_entry = tk.Entry(
    bd=0,
    bg="#D0B0B0",
    fg="#000716",
    highlightthickness=0,
    show="*"
)
password_entry.place(
    x=563.0,
    y=308.0,
    width=306.0,
    height=48.0
)

admin_button = tk.Button(
    text="Admin Login",
    font=("Kalam Bold", 14),
    bg="#0000FF",
    fg="#FFFFFF",
    relief="flat",
    command=lambda: login("admin")
)
admin_button.place(
    x=552.0,
    y=396.0,
    width=159.0,
    height=41.0
)

user_button = tk.Button(
    text="User Login",
    font=("Kalam Bold", 14),
    bg="#0000FF",
    fg="#FFFFFF",
    relief="flat",
    command=lambda: login("user")
)
user_button.place(
    x=727.0,
    y=396.0,
    width=162.0,
    height=45.0
)

try:
    bookmark_image = ImageTk.PhotoImage(Image.open("image_1.png"))
    canvas.create_image(829, 123, image=bookmark_image)

    announcement_image = ImageTk.PhotoImage(Image.open("image_2.png"))
    canvas.create_image(408, 396, image=announcement_image)
except FileNotFoundError:
    messagebox.showwarning("Image Not Found", "Ensure image_1.png and image_2.png are in the same directory.")

root.resizable(False, False)
root.mainloop()
