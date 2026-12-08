import tkinter as tk
import show_registration_gui
import ticket_booking_gui
import cancellation_gui
import report_v2_4


def open_show_page():
    show_registration_gui.open_show_registration()


def open_booking_page():
    ticket_booking_gui.open_ticket_booking()


def open_cancel_page():
    cancellation_gui.cancellationMenu(window)


def open_report_page():
    report_v2_4.reportMenu(window)


window = tk.Tk()
window.title("Stage Show Ticket Booking Assistant App")
window.geometry("550x340")

title = tk.Label(
    window,
    text="Stage Show Ticket Booking Assistant App",
    font=("Arial", 20, "bold")
)
title.pack(pady=30)

# 1. Zhen Yong - Show Registration & Management
tk.Button(window, text="Show Registration", width=25,
          command=open_show_page).pack(pady=10)

# 2. Chow Xin Yi - Show Listing & Ticket Booking
tk.Button(window, text="Ticket Booking", width=25,
          command=open_booking_page).pack(pady=10)

# 3. Sheila - Booking Cancellation & Refund
tk.Button(window, text="Booking Cancellation", width=25,
          command=open_cancel_page).pack(pady=10)

# 4. Sit Wei Yi - Payment & Sales Report
tk.Button(window, text="Payment & Sales Report", width=25,
          command=open_report_page).pack(pady=10)

window.mainloop()
