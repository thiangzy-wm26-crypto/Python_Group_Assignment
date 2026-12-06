
import tkinter as tk

window = tk.Tk()
window.title("Stage Show Ticket Booking Assistant App")
window.geometry("800x500")

title = tk.Label(
    window,
    text="Stage Show Ticket Booking Assistant App",
    font=("Arial", 20, "bold")
)
title.pack(pady=30)

tk.Button(window, text="Show Registration", width=25).pack(pady=10)
tk.Button(window, text="Ticket Booking", width=25).pack(pady=10)
tk.Button(window, text="Booking Cancellation", width=25).pack(pady=10)
tk.Button(window, text="Payment & Sales Report", width=25).pack(pady=10)

window.mainloop()
