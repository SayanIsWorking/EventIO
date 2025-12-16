import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageDraw

# Function to reset highlight color
def reset_color():
    highlight_label.config(bg="#1a1a1a")  # Reset to default color

# Function to handle "Click Here to Start"
def on_start_click(event):
    highlight_label["bg"] = "#e53935"  # Change color on click
    root.after(100, reset_color)  # Reset color after 100ms
    root.destroy()  # Close the current window
    import user_dash  # Redirect to user_dash.py

# Create the main window
root = tk.Tk()
root.title("Home Page")
root.configure(bg="#000000")  # Black background
root.state('zoomed')  # Full-screen mode

# Load and process the image
try:
    image = Image.open("photo1.jpeg")  # Ensure photo1.jpeg is in the same directory
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    image = image.resize((screen_width, screen_height))  # Resize the image to fit
    photo = ImageTk.PhotoImage(image)
except FileNotFoundError:
    messagebox.showerror("Error", "photo1.jpeg not found.")
    root.destroy()

# Display the background image
bg_label = tk.Label(root, image=photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# "Click Here to Start" label with hover effect
highlight_label = tk.Label(
    root,
    text="Click Here to Start...!!",
    font=("Arial", 24, "bold"),
    bg="#1a1a1a",
    fg="white",
    cursor="hand2"
)
highlight_label.place(relx=0.5, rely=0.8, anchor=tk.CENTER)

# Bind hover and click events
highlight_label.bind("<Enter>", lambda e: highlight_label.config(bg="#e53935", fg="black"))
highlight_label.bind("<Leave>", lambda e: highlight_label.config(bg="#1a1a1a", fg="white"))
highlight_label.bind("<Button-1>", on_start_click)

# Start the Tkinter event loop
root.mainloop()
