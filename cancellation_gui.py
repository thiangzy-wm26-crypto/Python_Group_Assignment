# ==========================================
# STAGE SHOW TICKET BOOKING SYSTEM
# BOOKING CANCELLATION MODULE (Module 3) - GUI VERSION
# ==========================================

import tkinter as tk
from tkinter import ttk, messagebox

import show_registration_gui
import ticket_booking_gui


# ---------- Data access (adapters to the other modules) ----------
# If Chow Xin Yi's module uses different names, change them HERE only.
def get_bookings():
    return ticket_booking_gui.bookings


def save_bookings():
    saver = getattr(ticket_booking_gui, "save_bookings", None)
    if callable(saver):
        saver()


def findShow(show_id):
    # shows come from shows.json (loaded by show_registration_gui)
    for show in show_registration_gui.shows:
        if show["show_id"].upper() == str(show_id).upper():
            return show
    return None


# ---------- Logic ----------
def findBooking(booking_id):
    for booking in get_bookings():
        if booking["booking_id"].lower() == booking_id.lower():
            return booking
    return None


# ---------- GUI ----------
class CancellationWindow:
    def __init__(self, parent=None):
        # Standalone -> own root window; merged into main menu -> Toplevel
        self.win = tk.Tk() if parent is None else tk.Toplevel(parent)
        self.standalone = parent is None
        self.win.title("Booking Cancellation")
        self.win.geometry("440x520")
        self.win.resizable(False, False)

        self.current_booking = None

        ttk.Label(self.win, text="BOOKING CANCELLATION",
                  font=("Segoe UI", 15, "bold")).pack(pady=(15, 10))

        # --- Search row ---
        search = ttk.Frame(self.win)
        search.pack(padx=20, fill="x")
        ttk.Label(search, text="Booking ID:").pack(side="left")
        self.id_var = tk.StringVar()
        self.id_entry = ttk.Entry(search, textvariable=self.id_var, width=18)
        self.id_entry.pack(side="left", padx=8)
        self.id_entry.bind("<Return>", lambda e: self.search())
        self.id_entry.focus()
        ttk.Button(search, text="Search", command=self.search).pack(side="left")

        # --- Status message ---
        self.msg_var = tk.StringVar()
        self.msg_label = ttk.Label(self.win, textvariable=self.msg_var,
                                   wraplength=400)
        self.msg_label.pack(pady=8)

        # --- Booking details ---
        self.details = ttk.LabelFrame(self.win, text="Booking Details")
        self.details.pack(padx=20, fill="x")
        self.detail_vars = {}
        for field in ("Booking ID", "Customer", "Show Title",
                      "Quantity", "Total Amount", "Status"):
            row = ttk.Frame(self.details)
            row.pack(fill="x", padx=10, pady=2)
            ttk.Label(row, text=field + ":", width=14).pack(side="left")
            var = tk.StringVar(value="-")
            ttk.Label(row, textvariable=var).pack(side="left")
            self.detail_vars[field] = var

        # --- Action buttons ---
        buttons = ttk.Frame(self.win)
        buttons.pack(pady=12)
        self.cancel_btn = ttk.Button(buttons, text="Cancel Booking",
                                     command=self.cancel, state="disabled")
        self.cancel_btn.pack(side="left", padx=5)
        ttk.Button(buttons, text="Clear", command=self.reset).pack(side="left", padx=5)
        ttk.Button(buttons, text="Back to Main Menu" if not self.standalone else "Exit",
                   command=self.win.destroy).pack(side="left", padx=5)

        # --- Receipt box ---
        self.receipt = tk.Text(self.win, height=9, width=50, state="disabled",
                               font=("Consolas", 10), bg="#f5f5f5")
        self.receipt.pack(padx=20, pady=(0, 15))

    # ----- helpers -----
    def set_message(self, text, color="black"):
        self.msg_var.set(text)
        self.msg_label.configure(foreground=color)

    def set_details(self, booking=None, show=None):
        if booking is None:
            for var in self.detail_vars.values():
                var.set("-")
            return
        self.detail_vars["Booking ID"].set(booking["booking_id"])
        self.detail_vars["Customer"].set(booking.get("cust_Name", "-"))
        self.detail_vars["Show Title"].set(
            show["show_title"] if show else "(show no longer exists)")
        self.detail_vars["Quantity"].set(booking["quantity"])
        self.detail_vars["Total Amount"].set("RM{:.2f}".format(booking["total_amt"]))
        self.detail_vars["Status"].set(booking["status"])

    def write_receipt(self, text):
        self.receipt.configure(state="normal")
        self.receipt.delete("1.0", "end")
        self.receipt.insert("end", text)
        self.receipt.configure(state="disabled")

    def reset(self):
        self.current_booking = None
        self.id_var.set("")
        self.set_message("")
        self.set_details(None)
        self.write_receipt("")
        self.cancel_btn.configure(state="disabled")
        self.id_entry.focus()

    # ----- actions -----
    def search(self):
        self.write_receipt("")
        self.cancel_btn.configure(state="disabled")
        self.current_booking = None

        booking_id = self.id_var.get().strip()
        if not booking_id:
            self.set_details(None)
            self.set_message("Please enter a Booking ID.", "red")
            return

        booking = findBooking(booking_id)

        # Invalid booking
        if booking is None:
            self.set_details(None)
            self.set_message("Invalid Booking ID.", "red")
            return

        show = findShow(booking["show_id"])
        self.set_details(booking, show)

        # Already cancelled
        if booking["status"] == "Cancelled":
            self.set_message("This booking is already cancelled.", "red")
            return

        self.current_booking = booking
        self.set_message("Booking found. Click 'Cancel Booking' to proceed.", "green")
        self.cancel_btn.configure(state="normal")

    def cancel(self):
        booking = self.current_booking
        if booking is None:
            return

        # Show may have been deleted in Show Registration after booking
        show = findShow(booking["show_id"])

        # Confirm
        if not messagebox.askyesno(
                "Confirm Cancellation",
                "Cancel {} ticket(s)?".format(booking["quantity"]),
                parent=self.win):
            self.set_message("Cancellation aborted.", "gray")
            return

        # Update status and restore tickets
        booking["status"] = "Cancelled"
        if show is not None:
            show["available_tickets"] += booking["quantity"]
            show_registration_gui.save_shows()   # persist to shows.json
        save_bookings()                           # persist booking status

        lines = [">>>>< Booking Cancelled!! ><<<<",
                 "-" * 10,
                 "Booking ID        : {}".format(booking["booking_id"])]
        if show is not None:
            lines += ["Show Title        : {}".format(show["show_title"]),
                      "Tickets Restored  : {}".format(booking["quantity"]),
                      "Available Tickets : {}".format(show["available_tickets"])]
        else:
            lines.append("Note: show no longer exists, tickets not restored.")
        lines += ["Refund Amount     : RM{:.2f}".format(booking["total_amt"]),
                  "-" * 10]

        self.write_receipt("\n".join(lines))
        self.set_details(booking, show)
        self.set_message("Booking cancelled successfully.", "green")
        self.cancel_btn.configure(state="disabled")
        self.current_booking = None


def cancellationMenu(parent=None):
    """Call from the main menu: cancellationMenu(root)"""
    window = CancellationWindow(parent)
    if parent is None:
        window.win.mainloop()


if __name__ == "__main__":
    cancellationMenu()
