import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import subprocess


def menu_action(action):
    if action == "CUSTOMER":
        try:
            import customer
        except ImportError:
            messagebox.showerror("Error", "The file 'customer.py' was not found!")
    elif action == "VENUES":
        try:
            subprocess.Popen(["python", "manage_venue.py"], shell=True)
        except FileNotFoundError:
            messagebox.showerror("Error", "The file 'manage_venue.py' was not found!")
    elif action == "EVENTS":
        try:
            subprocess.Popen(["python", "manage_event.py"], shell=True)
        except FileNotFoundError:
            messagebox.showerror("Error", "The file 'manage_event.py' was not found!")
    elif action == "LOGOUT":
        logout()
    else:
        print(f"{action} clicked")


def logout():
    try:
        subprocess.Popen(["python", "login2.py"], shell=True)
        root.destroy()
    except FileNotFoundError:
        messagebox.showerror("Error", "The file 'login2.py' was not found!")


root = tk.Tk()
root.title("Event Management System")
root.state('zoomed')

try:
    bg_image = Image.open("photo1.jpeg")
    bg_photo = ImageTk.PhotoImage(bg_image)
except FileNotFoundError:
    print("Error: 'photo1.jpeg' not found in the directory.")
    bg_photo = None

canvas = tk.Canvas(root, width=root.winfo_screenwidth(), height=root.winfo_screenheight())
canvas.pack(fill="both", expand=True)

if bg_photo:
    canvas.create_image(0, 0, image=bg_photo, anchor="nw")

canvas.create_rectangle(0, 0, root.winfo_screenwidth(), 80, fill="#000000", outline="")
canvas.create_text(
    root.winfo_screenwidth() // 2, 40,
    text="EVENT MANAGEMENT SYSTEM",
    fill="#FFD700",
    font=("Helvetica Bold", 36)
)

menu_items = ["MENU", "CUSTOMER", "VENUES", "EVENTS", "LOGOUT"]
y_offset = 100

for index, item in enumerate(menu_items):
    button = tk.Button(
        root,
        text=item,
        font=("Helvetica", 14, "bold"),
        bg="#000000" if index == 0 else "#FFFFFF",
        fg="#FFD700" if index == 0 else "#000000",
        relief="flat",
        command=lambda action=item: menu_action(action)
    )
    button.place(x=20, y=y_offset, width=200, height=50)
    y_offset += 60

root.mainloop()
