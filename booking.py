import tkinter as tk
from tkinter import ttk, LabelFrame, messagebox
from tkinter.constants import RIDGE
from PIL import Image, ImageTk
import mysql.connector
import subprocess


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="jerry",
        database="eventmanagement"
    )


def fetch_event_names():
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("SELECT event_name FROM events")
        event_names = [row[0] for row in cursor.fetchall()]
        con.close()
        return event_names
    except Exception as e:
        messagebox.showerror("Error", f"Error fetching event names: {e}")
        return []


def book_event():
    if not all([entry_customer_name.get(), entry_email.get(), entry_contact.get(), combo_event_name.get()]):
        messagebox.showwarning("Warning", "All fields are required!")
        return
    try:
        con = connect_db()
        cursor = con.cursor()
        query = """
        INSERT INTO bookings (CustomerName, Email, Contact, event_id, PaymentStatus)
        VALUES (%s, %s, %s, (SELECT event_id FROM events WHERE event_name = %s), 'Pending')
        """
        data = (
            entry_customer_name.get(),
            entry_email.get(),
            entry_contact.get(),
            combo_event_name.get()
        )
        cursor.execute(query, data)
        con.commit()
        con.close()

        messagebox.showinfo("Success", "Booking saved successfully! Redirecting to payment page...")

        subprocess.Popen(["python", "payment.py"])

    except Exception as e:
        messagebox.showerror("Error", f"Error saving booking: {e}")


def clear_fields():
    entry_customer_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_contact.delete(0, tk.END)
    combo_event_name.set("")


def logout():
    subprocess.Popen(["python", "login2.py"])
    root.destroy()


root = tk.Tk()
root.state("zoomed")
root.title("Book Event")

background_image = Image.open("photo1.jpeg")
background_photo = ImageTk.PhotoImage(background_image.resize((root.winfo_screenwidth(), root.winfo_screenheight())))
background_label = tk.Label(root, image=background_photo)
background_label.place(relwidth=1, relheight=1)

header_frame = tk.Frame(root, bg="#000000", height=60)
header_frame.pack(side="top", fill="x")

header_label = tk.Label(
    header_frame,
    text="Book Your Event",
    font=("Times New Roman", 20),
    bg="#000000",
    fg="#FFD700"
)
header_label.pack(side="left", padx=20)

logout_button = tk.Button(
    header_frame,
    text="Logout",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    command=logout
)
logout_button.pack(side="right", padx=10, pady=10)

labelleftframe = LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Booking Details",
    font=("Times New Roman", 16, "bold"),
    padx=5,
    bg="#F5F5F5"
)
labelleftframe.place(relx=0.5, rely=0.5, anchor="center", width=500, height=500)

form_heading = tk.Label(
    labelleftframe,
    text="Hola Amigo..!!",
    font=("Times New Roman", 18, "bold"),
    bg="#F5F5F5",
    fg="black"
)
form_heading.place(relx=0.5, y=10, anchor="n")

fields = ["Customer Name", "Email", "Contact", "Event Name"]
entries = []
y_offset = 60

event_names = fetch_event_names()

for i, field in enumerate(fields):
    tk.Label(labelleftframe, text=field + ":", font=("Arial", 12), anchor="w", bg="#F5F5F5").place(x=10, y=y_offset)

    if field == "Event Name":
        combo_event_name = ttk.Combobox(labelleftframe, values=event_names, font=("Arial", 12), state="readonly", width=30)
        combo_event_name.place(x=180, y=y_offset)
        entries.append(combo_event_name)
    else:
        entry = tk.Entry(labelleftframe, width=32, font=("Arial", 12), bg="#FFFFE0")
        entry.place(x=180, y=y_offset)
        entries.append(entry)

    y_offset += 50

entry_customer_name, entry_email, entry_contact, combo_event_name = entries

tk.Button(labelleftframe, text="Book", font=("Arial", 12, "bold"), bg="blue", fg="white", width=10, command=book_event).place(x=180, y=380)
tk.Button(labelleftframe, text="Clear", font=("Arial", 12, "bold"), bg="green", fg="white", width=10, command=clear_fields).place(x=300, y=380)

root.mainloop()
