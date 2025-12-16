import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.constants import RIDGE
from tkcalendar import DateEntry
import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="jerry",
        database="eventmanagement"
    )


def save_event():
    try:
        con = connect_db()
        cursor = con.cursor()
        query = """
        INSERT INTO events (event_name, event_date, venue_id)
        VALUES (%s, %s, (SELECT VenueID FROM venues WHERE VenueName = %s))
        """
        data = (
            entry_event_name.get(),
            calendar_event_date.get_date().strftime('%Y-%m-%d'),
            combo_venue_name.get(),
        )
        cursor.execute(query, data)
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Event saved successfully!")
        fetch_events()
    except Exception as e:
        messagebox.showerror("Error", f"Error saving event: {e}")


def fetch_events():
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("""
        SELECT e.event_id, e.event_name, e.event_date, v.VenueName
        FROM events e
        LEFT JOIN venues v ON e.venue_id = v.VenueID
        """)
        rows = cursor.fetchall()
        event_table.delete(*event_table.get_children())
        for row in rows:
            event_table.insert("", "end", values=row)
        con.close()
    except Exception as e:
        messagebox.showerror("Error", f"Error fetching events: {e}")


def fetch_venue_names():
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("SELECT VenueName FROM venues")
        venue_names = [row[0] for row in cursor.fetchall()]
        con.close()
        return venue_names
    except Exception as e:
        messagebox.showerror("Error", f"Error fetching venue names: {e}")
        return []


def delete_event():
    try:
        selected = event_table.focus()
        if not selected:
            messagebox.showwarning("Warning", "Select an event to delete")
            return
        values = event_table.item(selected, "values")
        event_id = values[0]
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("DELETE FROM events WHERE event_id = %s", (event_id,))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Event deleted successfully!")
        fetch_events()
    except Exception as e:
        messagebox.showerror("Error", f"Error deleting event: {e}")


def clear_fields():
    entry_event_name.delete(0, tk.END)
    calendar_event_date.set_date("")
    combo_venue_name.set("")


root = tk.Tk()
root.geometry("1295x700+230+120")
root.title("Manage Events")
root.configure(bg="#FFFFFF")

header_frame = tk.Frame(root, bg="#000000", height=60)
header_frame.pack(side="top", fill="x")

header_label = tk.Label(
    header_frame,
    text="Manage Events",
    font=("Times New Roman", 20),
    bg="#000000",
    fg="#FFD700"
)
header_label.pack(pady=10)

labelleftframe = tk.LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Event Details",
    font=("Times New Roman", 16, "bold"),
    padx=5
)
labelleftframe.place(x=30, y=70, width=425, height=600)

tk.Label(labelleftframe, text="Event Name:", font=("Arial", 12), anchor="w").grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_event_name = tk.Entry(labelleftframe, width=30, font=("Arial", 12), bg="#FFFFE0")
entry_event_name.grid(row=0, column=1, padx=10, pady=10, sticky="w")

tk.Label(labelleftframe, text="Event Date:", font=("Arial", 12), anchor="w").grid(row=1, column=0, padx=10, pady=10, sticky="w")
calendar_event_date = DateEntry(labelleftframe, font=("Arial", 12), width=28, date_pattern="yyyy-MM-dd", background="darkblue", foreground="white", borderwidth=2)
calendar_event_date.grid(row=1, column=1, padx=10, pady=10, sticky="w")

tk.Label(labelleftframe, text="Venue Name:", font=("Arial", 12), anchor="w").grid(row=2, column=0, padx=10, pady=10, sticky="w")
venue_names = fetch_venue_names()
combo_venue_name = ttk.Combobox(labelleftframe, values=venue_names, font=("Arial", 12), state="readonly", width=28)
combo_venue_name.grid(row=2, column=1, padx=10, pady=10, sticky="w")

button_frame = tk.Frame(labelleftframe, bg="#FFFFFF")
button_frame.grid(row=5, column=0, columnspan=2, pady=20)

tk.Button(button_frame, text="Save", font=("Arial", 12, "bold"), bg="blue", fg="white", width=8, command=save_event).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Delete", font=("Arial", 12, "bold"), bg="red", fg="white", width=8, command=delete_event).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="Clear", font=("Arial", 12, "bold"), bg="gray", fg="white", width=8, command=clear_fields).grid(row=0, column=2, padx=10)

rightframe = tk.LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Event List",
    font=("Times New Roman", 16, "bold"),
    padx=5
)
rightframe.place(x=480, y=70, width=770, height=600)

columns = ["Event ID", "Event Name", "Event Date", "Venue Name"]
event_table = ttk.Treeview(rightframe, columns=columns, show="headings")

for col in columns:
    event_table.heading(col, text=col)
    event_table.column(col, width=180)

event_table.place(x=10, y=70, width=740, height=500)

scrollbar_y = ttk.Scrollbar(rightframe, orient="vertical", command=event_table.yview)
scrollbar_y.place(x=750, y=70, height=500)

event_table.configure(yscrollcommand=scrollbar_y.set)

fetch_events()

root.mainloop()
