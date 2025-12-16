import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.constants import RIDGE
import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="jerry",
        database="eventmanagement"
    )


def save_venue():
    try:
        con = connect_db()
        cursor = con.cursor()
        query = """
        INSERT INTO venues (VenueName, Location, Capacity, Availability)
        VALUES (%s, %s, %s, %s)
        """
        data = (
            entry_venue_name.get(),
            entry_location.get(),
            int(entry_capacity.get()),
            availability_var.get()
        )
        cursor.execute(query, data)
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Venue saved successfully!")
        fetch_venues()
    except ValueError:
        messagebox.showerror("Error", "Capacity must be an integer!")
    except Exception as e:
        messagebox.showerror("Error", f"Error saving venue: {e}")


def fetch_venues():
    try:
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("SELECT * FROM venues")
        rows = cursor.fetchall()
        venue_table.delete(*venue_table.get_children())
        for row in rows:
            venue_table.insert("", "end", values=row)
        con.close()
    except Exception as e:
        messagebox.showerror("Error", f"Error fetching venues: {e}")


def delete_venue():
    try:
        selected = venue_table.focus()
        if not selected:
            messagebox.showwarning("Warning", "Select a venue to delete")
            return
        values = venue_table.item(selected, "values")
        venue_id = values[0]
        con = connect_db()
        cursor = con.cursor()
        cursor.execute("DELETE FROM venues WHERE VenueID = %s", (venue_id,))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Venue deleted successfully!")
        fetch_venues()
    except Exception as e:
        messagebox.showerror("Error", f"Error deleting venue: {e}")


def clear_fields():
    entry_venue_name.delete(0, tk.END)
    entry_location.delete(0, tk.END)
    entry_capacity.delete(0, tk.END)
    availability_var.set("Available")


root = tk.Tk()
root.geometry("1295x700+230+120")
root.title("Manage Venues")
root.configure(bg="#FFFFFF")

header_frame = tk.Frame(root, bg="#000000", height=60)
header_frame.pack(side="top", fill="x")

header_label = tk.Label(
    header_frame,
    text="Manage Venues",
    font=("Times New Roman", 20),
    bg="#000000",
    fg="#FFD700"
)
header_label.pack(pady=10)

labelleftframe = tk.LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Venue Details",
    font=("Times New Roman", 16, "bold"),
    padx=5
)
labelleftframe.place(x=30, y=70, width=425, height=600)

tk.Label(labelleftframe, text="Venue Name:", font=("Arial", 12), anchor="w").grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_venue_name = tk.Entry(labelleftframe, width=30, font=("Arial", 12), bg="#FFFFE0")
entry_venue_name.grid(row=0, column=1, padx=10, pady=10, sticky="w")

tk.Label(labelleftframe, text="Location:", font=("Arial", 12), anchor="w").grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_location = tk.Entry(labelleftframe, width=30, font=("Arial", 12), bg="#FFFFE0")
entry_location.grid(row=1, column=1, padx=10, pady=10, sticky="w")

tk.Label(labelleftframe, text="Capacity:", font=("Arial", 12), anchor="w").grid(row=2, column=0, padx=10, pady=10, sticky="w")
entry_capacity = tk.Entry(labelleftframe, width=30, font=("Arial", 12), bg="#FFFFE0")
entry_capacity.grid(row=2, column=1, padx=10, pady=10, sticky="w")

tk.Label(labelleftframe, text="Availability:", font=("Arial", 12), anchor="w").grid(row=3, column=0, padx=10, pady=10, sticky="w")
availability_var = tk.StringVar(value="Available")
radio_available = tk.Radiobutton(
    labelleftframe, text="Available", variable=availability_var, value="Available", font=("Arial", 12), bg="#FFFFFF"
)
radio_available.grid(row=3, column=1, padx=10, pady=5, sticky="w")
radio_not_available = tk.Radiobutton(
    labelleftframe, text="Not Available", variable=availability_var, value="Not Available", font=("Arial", 12), bg="#FFFFFF"
)
radio_not_available.grid(row=4, column=1, padx=10, pady=5, sticky="w")

button_frame = tk.Frame(labelleftframe, bg="#FFFFFF")
button_frame.grid(row=5, column=0, columnspan=2, pady=20)

tk.Button(button_frame, text="Save", font=("Arial", 12, "bold"), bg="blue", fg="white", width=8, command=save_venue).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Delete", font=("Arial", 12, "bold"), bg="red", fg="white", width=8, command=delete_venue).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="Clear", font=("Arial", 12, "bold"), bg="gray", fg="white", width=8, command=clear_fields).grid(row=0, column=2, padx=10)

rightframe = tk.LabelFrame(
    root,
    bd=2,
    relief=RIDGE,
    text="Venue List",
    font=("Times New Roman", 16, "bold"),
    padx=5
)
rightframe.place(x=480, y=70, width=770, height=600)

columns = ["Venue ID", "Venue Name", "Location", "Capacity", "Availability"]
venue_table = ttk.Treeview(rightframe, columns=columns, show="headings")

for col in columns:
    venue_table.heading(col, text=col)
    venue_table.column(col, width=150)

venue_table.place(x=10, y=70, width=740, height=500)

scrollbar_y = ttk.Scrollbar(rightframe, orient="vertical", command=venue_table.yview)
scrollbar_y.place(x=750, y=70, height=500)

venue_table.configure(yscrollcommand=scrollbar_y.set)

fetch_venues()

root.mainloop()
