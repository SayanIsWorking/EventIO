import tkinter as tk
from tkinter import messagebox
import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="jerry",
        database="eventmanagement"
    )


def update_payment_status():
    try:
        con = connect_db()
        cursor = con.cursor()

        cursor.execute("SELECT MAX(bookingid) FROM bookings")
        result = cursor.fetchone()
        latest_booking_id = result[0]

        if latest_booking_id:
            query = "UPDATE bookings SET PaymentStatus = 'Paid' WHERE bookingid = %s"
            cursor.execute(query, (latest_booking_id,))
            con.commit()
            messagebox.showinfo("Success", "Payment successful! Thank you for your booking.")
            root.destroy()
        else:
            messagebox.showwarning("Warning", "No bookings found to update!")

        con.close()
    except Exception as e:
        messagebox.showerror("Error", f"Error updating payment status: {e}")


root = tk.Tk()
root.geometry("400x300")
root.title("Payment Page")
root.configure(bg="#FFFFFF")

header_label = tk.Label(
    root,
    text="Payment Page",
    font=("Times New Roman", 20, "bold"),
    bg="#FFFFFF",
    fg="#000000"
)
header_label.pack(pady=30)

pay_button = tk.Button(
    root,
    text="Pay",
    font=("Arial", 16, "bold"),
    bg="green",
    fg="white",
    width=10,
    command=update_payment_status
)
pay_button.pack(pady=50)

footer_label = tk.Label(
    root,
    text="Click 'Pay' to complete your booking.",
    font=("Arial", 12),
    bg="#FFFFFF",
    fg="#555555"
)
footer_label.pack(pady=10)

root.mainloop()
