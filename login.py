import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector


def open_login():
    root.destroy()
    try:
        import login2
    except ImportError:
        messagebox.showerror("Error", "The file login2.py was not found!")


def register_user():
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

        check_query = "SELECT username FROM login_details WHERE username = %s"
        cursor.execute(check_query, (username,))
        result = cursor.fetchone()

        if result:
            messagebox.showwarning("Registration Error", "This username is already registered!")
        else:
            query = "INSERT INTO login_details (username, password, role) VALUES (%s, %s, %s)"
            cursor.execute(query, (username, password, "user"))
            conn.commit()
            messagebox.showinfo("Success", "User registered successfully!")

            username_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


root = tk.Tk()
root.geometry("1000x600")
root.title("Sign Up Page")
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
    609, 127,
    anchor="nw",
    text="Sign Up",
    fill="#000000",
    font=("Kalam Regular", 48 * -1)
)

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

signin_button = tk.Button(
    text="Log In",
    font=("Kalam Bold", 14),
    bg="#0000FF",
    fg="#FFFFFF",
    relief="flat",
    command=open_login
)
signin_button.place(
    x=560.0,
    y=396.0,
    width=150.0,
    height=45.0
)

register_button = tk.Button(
    text="Register",
    font=("Kalam Bold", 14),
    bg="#0000FF",
    fg="#FFFFFF",
    relief="flat",
    command=register_user
)
register_button.place(
    x=725.0,
    y=396.0,
    width=150.0,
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
