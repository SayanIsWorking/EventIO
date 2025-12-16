import tkinter as tk
from tkinter import ttk, LabelFrame, messagebox
from tkinter.constants import RIDGE
import mysql.connector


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


def save_booking():
    if not all([entry_customer_name.get(), entry_email.get(), entry_contact.get(), combo_event_name.get(), combo_payment_status.get()]):
        messagebox.showwarning("Warning", "All fields are required!")
        return
    try:
        con = connect_db()
        cursor = con.cursor()
        query = """
        INSERT INTO bookings (CustomerName, Email, Contact, event_id, PaymentStatus)
        VALUES (%s, %s, %s, (SELECT event_id FROM events WHERE event_name = %s), %s)
        """
        data = (
            entry_customer_name.get(),
            entry_email.get(),
            entry_contact.get(),
            combo_event_name.get(),
            combo_payment_status.get(),
        )
        cursor.execute(query, data)
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Booking saved successfully!")
        fetch_data()
    except Exception as e:
        messagebox.showerror("Error", f"Error saving booking: {e}")


def fetch_data():
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("""
        SELECT b.BookingID, b.CustomerName, b.Email, b.Contact, e.event_name, b.BookingDate, b.PaymentStatus
        FROM bookings b
        JOIN events e ON b.event_id = e.event_id
        """)
        rows = cursor.fetchall()
        booking_table.delete(*booking_table.get_children())
        for row in rows:
            booking_table.insert("", "end", values=row)
        con.close()
    except Exception as e:
        messagebox.showerror("Error", f"Error fetching data: {e}")


def search_booking():
    query = entry_search.get().strip()
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("""
        SELECT b.BookingID, b.CustomerName, b.Email, b.Contact, e.event_name, b.BookingDate, b.PaymentStatus
        FROM bookings b
        JOIN events e ON b.event_id = e.event_id
        WHERE b.CustomerName LIKE %s
        """, (f"%{query}%",))
        rows = cursor.fetchall()
        booking_table.delete(*booking_table.get_children())
        for row in rows:
            booking_table.insert("", "end", values=row)
        con.close()
    except Exception as e:
        messagebox.showerror("Error", f"Error searching bookings: {e}")


def update_booking():
    selected = booking_table.focus()
    if not selected:
        messagebox.showwarning("Warning", "No record selected!")
        return
    data = booking_table.item(selected)["values"]
    if not all([entry_customer_name.get(), entry_email.get(), entry_contact.get(), combo_event_name.get(), combo_payment_status.get()]):
        messagebox.showwarning("Warning", "All fields are required!")
        return
    try:
        con = connect_db()
        cursor = con.cursor()
        query = """
        UPDATE bookings
        SET CustomerName = %s, Email = %s, Contact = %s, event_id = (SELECT event_id FROM events WHERE event_name = %s), PaymentStatus = %s
        WHERE BookingID = %s
        """
        data = (
            entry_customer_name.get(),
            entry_email.get(),
            entry_contact.get(),
            combo_event_name.get(),
            combo_payment_status.get(),
            data[0],
        )
        cursor.execute(query, data)
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Booking updated successfully!")
        fetch_data()
    except Exception as e:
        messagebox.showerror("Error", f"Error updating booking: {e}")


def delete_booking():
    selected = booking_table.focus()
    if not selected:
        messagebox.showwarning("Warning", "No record selected!")
        return
    data = booking_table.item(selected)["values"]
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this booking?")
    if not confirm:
        return
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("DELETE FROM bookings WHERE BookingID = %s", (data[0],))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Booking deleted successfully!")
        fetch_data()
    except Exception as e:
        messagebox.showerror("Error", f"Error deleting booking: {e}")


def clear_fields():
    entry_customer_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_contact.delete(0, tk.END)
    combo_event_name.set("")
    combo_payment_status.set("")


root = tk.Tk()
root.geometry("1295x700+230+120")
root.title("Manage Bookings")
root.configure(bg="#FFFFFF")

header_frame = tk.Frame(root, bg="#000000", height=60)
header_frame.pack(side="top", fill="x")

header_label = tk.Label(
    header_frame,
    text="Manage Bookings",
    font=("Times New Roman", 20),
    bg="#000000",
    fg="#FFD700"
)
header_label.pack(pady=10)

labelleftframe = LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Booking Details",
    font=("Times New Roman", 16, "bold"),
    padx=5
)
labelleftframe.place(x=30, y=70, width=425, height=500)

fields = ["Customer Name", "Email", "Contact", "Event Name", "Payment Status"]
entries = []
y_offset = 20

event_names = fetch_event_names()

for i, field in enumerate(fields):
    tk.Label(labelleftframe, text=field + ":", font=("Arial", 12), anchor="w").place(x=10, y=y_offset)

    if field == "Event Name":
        combo_event_name = ttk.Combobox(labelleftframe, values=event_names, font=("Arial", 12), state="readonly", width=23)
        combo_event_name.place(x=180, y=y_offset)
        entries.append(combo_event_name)
    elif field == "Payment Status":
        combo_payment_status = ttk.Combobox(labelleftframe, values=["Paid", "Pending", "Cancelled"], font=("Arial", 12), state="readonly", width=23)
        combo_payment_status.place(x=180, y=y_offset)
        entries.append(combo_payment_status)
    else:
        entry = tk.Entry(labelleftframe, width=25, font=("Arial", 12), bg="#FFFFE0")
        entry.place(x=180, y=y_offset)
        entries.append(entry)

    y_offset += 50

entry_customer_name, entry_email, entry_contact, combo_event_name, combo_payment_status = entries

tk.Button(labelleftframe, text="Save", font=("Arial", 12, "bold"), bg="blue", fg="white", width=8, command=save_booking).place(x=10, y=400)
tk.Button(labelleftframe, text="Update", font=("Arial", 12, "bold"), bg="orange", fg="white", width=8, command=update_booking).place(x=110, y=400)
tk.Button(labelleftframe, text="Delete", font=("Arial", 12, "bold"), bg="red", fg="white", width=8, command=delete_booking).place(x=210, y=400)
tk.Button(labelleftframe, text="Clear", font=("Arial", 12, "bold"), bg="green", fg="white", width=8, command=clear_fields).place(x=310, y=400)

rightframe = LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Search Bookings",
    font=("Times New Roman", 16, "bold"),
    padx=5
)
rightframe.place(x=480, y=70, width=770, height=600)

entry_search = tk.Entry(rightframe, width=30, font=("Arial", 12), bg="#FFFFE0")
entry_search.place(x=10, y=20)
tk.Button(rightframe, text="Search", font=("Arial", 12, "bold"), bg="green", fg="white", command=search_booking).place(x=300, y=15)

columns = ["Booking ID", "Customer Name", "Email", "Contact", "Event Name", "Booking Date", "Payment Status"]
booking_table = ttk.Treeview(rightframe, columns=columns, show="headings")

for col in columns:
    booking_table.heading(col, text=col)
    booking_table.column(col, width=150)

booking_table.place(x=10, y=70, width=740, height=500)

scrollbar_y = ttk.Scrollbar(rightframe, orient="vertical", command=booking_table.yview)
scrollbar_y.place(x=750, y=70, height=500)

scrollbar_x = ttk.Scrollbar(rightframe, orient="horizontal", command=booking_table.xview)
scrollbar_x.place(x=10, y=570, width=740)

booking_table.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

fetch_data()

root.mainloop()
