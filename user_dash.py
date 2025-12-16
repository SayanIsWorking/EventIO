import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


def open_login():
    root.destroy()
    try:
        import login2
    except ImportError:
        messagebox.showerror("Error", "The file login2.py was not found!")


def on_book_click(event_text):
    root.destroy()
    try:
        import login2
    except ImportError:
        messagebox.showerror("Error", "The file login2.py was not found!")


def on_enter(event, rect):
    canvas.itemconfig(rect, fill="#FFD700")


def on_leave(event, rect):
    canvas.itemconfig(rect, fill="#D3D3D3")


root = tk.Tk()
root.title("Discover Page")
root.state('zoomed')
root.configure(bg="#000000")

canvas = tk.Canvas(
    root,
    bg="#000000",
    bd=0,
    highlightthickness=0,
    relief="ridge"
)
canvas.pack(fill="both", expand=True)

canvas.create_rectangle(0, 0, root.winfo_screenwidth(), 80, fill="#FF0000", outline="")

canvas.create_text(
    20, 20,
    anchor="nw",
    text="Discover>>>",
    fill="#FFFFFF",
    font=("Helvetica Bold", 36)
)

login_button = tk.Button(
    root,
    text="Login | Register",
    font=("Helvetica", 16),
    bg="#000000",
    fg="#FFFFFF",
    relief="flat",
    command=open_login
)
login_button.place(x=root.winfo_screenwidth() - 200, y=20, width=180, height=50)

try:
    event1_image = Image.open("event1.jpeg").resize((260, 180), Image.Resampling.LANCZOS)
    event2_image = Image.open("event2.jpeg").resize((260, 180), Image.Resampling.LANCZOS)
    event1_photo = ImageTk.PhotoImage(event1_image)
    event2_photo = ImageTk.PhotoImage(event2_image)
except FileNotFoundError:
    event1_photo = event2_photo = None
    print("Error: 'event1.jpeg' or 'event2.jpeg' not found!")

positions = [
    (100, 150, "Event 1", event1_photo),
    (450, 150, "Event 2", event2_photo),
    (800, 150, "Event 3", event1_photo),
    (100, 500, "Event 4", event2_photo),
    (450, 500, "Event 5", event1_photo),
    (800, 500, "Event 6", event2_photo)
]

for pos in positions:
    x, y, text, image = pos
    rect = canvas.create_rectangle(x, y, x + 300, y + 320, fill="#D3D3D3", outline="")

    if image:
        canvas.create_image(x + 20, y + 20, anchor="nw", image=image)

    event_text = canvas.create_text(
        x + 20, y + 220,
        anchor="nw",
        text="Starts from 399 Rs.\n3 hrs.\nPhoenix Market City",
        fill="#000000",
        font=("Helvetica", 14)
    )

    book_button = tk.Button(
        root,
        text="Book",
        font=("Helvetica", 14),
        bg="#00FF00",
        fg="#000000",
        relief="flat",
        command=lambda t=text: on_book_click(t)
    )
    book_button.place(x=x + 220, y=y + 240, width=70, height=40)

    canvas.tag_bind(rect, "<Enter>", lambda e, r=rect: on_enter(e, r))
    canvas.tag_bind(rect, "<Leave>", lambda e, r=rect: on_leave(e, r))

root.mainloop()
