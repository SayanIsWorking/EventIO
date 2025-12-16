import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector


def fetch_event_names():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="your_user",
            password="your_password",
            database="eventmanagement"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT event_name FROM events LIMIT 6")
        events = [row[0] for row in cursor.fetchall()]
        conn.close()
        return events if events else ["Event 1", "Event 2", "Event 3", "Event 4", "Event 5", "Event 6"]
    except mysql.connector.Error as e:
        print("Database Error:", e)
        return ["Event 1", "Event 2", "Event 3", "Event 4", "Event 5", "Event 6"]


event_names = fetch_event_names()


def open_login():
    root.destroy()
    try:
        import login2
    except ImportError:
        messagebox.showerror("Error", "The file login2.py was not found!")


def on_book_click(event_name):
    root.destroy()
    try:
        import booking
        booking.booking_form(event_name)
    except ImportError:
        messagebox.showerror("Error", "The file booking.py was not found!")


def on_enter(event, rect):
    canvas.itemconfig(rect, fill="#FFD700")


def on_leave(event, rect):
    canvas.itemconfig(rect, fill="#D3D3D3")


root = tk.Tk()
root.title("Discover Page")
root.state('zoomed')
root.configure(bg="#000000")

canvas = tk.Canvas(root, bg="#000000", bd=0, highlightthickness=0, relief="ridge")
canvas.pack(fill="both", expand=True)

canvas.create_rectangle(0, 0, root.winfo_screenwidth(), 80, fill="#FF0000", outline="")

canvas.create_text(20, 20, anchor="nw", text="Discover>>>", fill="#FFFFFF", font=("Helvetica Bold", 36))

login_button = tk.Button(root, text="Logout", font=("Helvetica", 16), bg="#000000", fg="#FFFFFF", relief="flat", command=open_login)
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
    (100, 150, event_names[0], event1_photo, "Starts from 399 Rs.\n2 hrs.\nCentral Mall"),
    (450, 150, event_names[1], event2_photo, "Entry Free!\n5 hrs.\nCity Park"),
    (800, 150, event_names[2], event1_photo, "Starts from 999 Rs.\n4 hrs.\nMusic Arena"),
    (100, 500, event_names[3], event2_photo, "Starts from 499 Rs.\n3 hrs.\nArt Gallery"),
    (450, 500, event_names[4], event1_photo, "Starts from 299 Rs.\n1 hr.\nDowntown Cafe"),
    (800, 500, event_names[5], event2_photo, "Starts from 799 Rs.\n6 hrs.\nConvention Center")
]

for pos in positions:
    x, y, event_name, image, description = pos
    rect = canvas.create_rectangle(x, y, x + 300, y + 320, fill="#D3D3D3", outline="")

    if image:
        canvas.create_image(x + 20, y + 20, anchor="nw", image=image)

    canvas.create_text(x + 20, y + 220, anchor="nw", text=description, fill="#000000", font=("Helvetica", 14))

    book_button = tk.Button(root, text="Book", font=("Helvetica", 14), bg="#00FF00", fg="#000000", relief="flat", command=lambda e=event_name: on_book_click(e))
    book_button.place(x=x + 220, y=y + 240, width=70, height=40)

    canvas.tag_bind(rect, "<Enter>", lambda e, r=rect: on_enter(e, r))
    canvas.tag_bind(rect, "<Leave>", lambda e, r=rect: on_leave(e, r))

canvas.create_rectangle(root.winfo_screenwidth() - 300, 80, root.winfo_screenwidth(), root.winfo_screenheight(), fill="#1E1E1E", outline="")

canvas.create_text(root.winfo_screenwidth() - 290, 100, anchor="nw", text="Trending Events", fill="#FFFFFF", font=("Helvetica Bold", 24))

trending_events = ["Concert Night", "Art Festival", "Tech Meetup", "Food Fiesta", "Startup Showcase"]
for i, event in enumerate(trending_events):
    canvas.create_text(root.winfo_screenwidth() - 280, 150 + i * 60, anchor="nw", text=f"{i + 1}. {event}", fill="#FFDD44", font=("Helvetica", 18))

root.mainloop()
