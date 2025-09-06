import tkinter as tk

# Function that handles button press
def button_pressed(value):
    display_label.config(text=f"You pressed: {value}")

# Create the main window
root = tk.Tk()
root.title("Button Press GUI")
root.geometry("300x200")

# Display label
display_label = tk.Label(root, text="Press a button", font=("Arial", 14))
display_label.pack(pady=20)

# Buttons
btn_a = tk.Button(root, text="A", width=10, height=2, command=lambda: button_pressed("A"))
btn_a.pack(pady=5)

btn_b = tk.Button(root, text="B", width=10, height=2, command=lambda: button_pressed("B"))
btn_b.pack(pady=5)

btn_c = tk.Button(root, text="C", width=10, height=2, command=lambda: button_pressed("C"))
btn_c.pack(pady=5)

# Run the Tkinter loop
root.mainloop()
