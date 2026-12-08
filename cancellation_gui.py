import tkinter as tk
from tkinter import messagebox

import show_registration_gui
import ticket_booking_gui


def find_booking(booking_id):
    for b in ticket_booking_gui.bookings:
        if b["booking_id"].lower() == booking_id.lower():
            return b
    return None


def find_show(show_id):
    for s in show_registration_gui.shows:
        if s["show_id"].lower() == show_id.lower():
            return s
    return None


class CancelBookFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

    #->Title
        title = tk.Label(self, text="==Booking Cancellation==",
                         font=("Arial Black", 12))
        title.pack(padx=10, pady=(0, 8))

    #->Table
        self.booking_listbox = tk.Listbox(self, height=10, width=90, font=("Courier", 10))
        self.booking_listbox.pack(padx=10, pady=5)
        self.booking_listbox.bind("<<ListboxSelect>>", self.on_select)
        self.row_ids = []

    #->Form
        form = tk.LabelFrame(self, text="Cancel Booking", padx=10, pady=10)
        form.pack(fill="x", padx=10, pady=5)

        tk.Label(form, text="Booking ID:").grid(row=0, column=0, sticky=tk.W + tk.E,
                                                padx=5, pady=5)
        self.booking_id_entry = tk.Entry(form, width=15)
        self.booking_id_entry.grid(row=0, column=1, padx=5, pady=5)
        self.booking_id_entry.bind("<Return>", lambda e: self.cancel_booking())

        tk.Button(form, text="Cancel Booking",
                  command=self.cancel_booking).grid(row=0, column=2, padx=10)

        tk.Button(self, text="Refresh Bookings",
                  command=self.booking_list).pack(pady=5)

        self.booking_list()

    def booking_list(self):
        self.booking_listbox.delete(0, tk.END)
        self.row_ids = []
        for b in ticket_booking_gui.bookings:
            show = find_show(b["show_id"])
            show_title = show["show_title"] if show else "(deleted show)"
            line = (f"{b['booking_id']:<6}| {show_title:<20.20}| "
                    f"{b.get('cust_Name', '-'):<14.14}| Qty: {b['quantity']:<3}| "
                    f"RM{b['total_amt']:>8.2f} | {b['status']}")
            self.booking_listbox.insert(tk.END, line)
            self.row_ids.append(b["booking_id"])

    def on_select(self, event):
        selection = self.booking_listbox.curselection()
        if not selection:
            return
        self.booking_id_entry.delete(0, tk.END)
        self.booking_id_entry.insert(0, self.row_ids[selection[0]])

    def cancel_booking(self):
        booking_id = self.booking_id_entry.get().strip()

        if booking_id == "":
            messagebox.showerror("Error", "Please enter a Booking ID!")
            return

        booking = find_booking(booking_id)
        if booking is None:
            messagebox.showerror("Error", "Invalid Booking ID.")
            return

        if booking["status"] == "Cancelled":
            messagebox.showwarning("Warning", "This booking is already cancelled.")
            return

        # Show may have been hard-deleted in Show Registration after booking
        show = find_show(booking["show_id"])

        if not messagebox.askyesno("Confirm Cancellation",
                                   f"Cancel {booking['quantity']} ticket(s)?"):
            return

    #>>Update status and restore tickets
        booking["status"] = "Cancelled"
        ticket_booking_gui.save_bookings()
        if show is not None:
            show["available_tickets"] += booking["quantity"]
            show_registration_gui.save_shows()

    #>>Receipt
        msg = "Booking ID        : " + booking["booking_id"] + "\n"
        if show is not None:
            msg += ("Show Title        : " + show["show_title"] + "\n" +
                    "Tickets Restored  : " + str(booking["quantity"]) + "\n" +
                    "Available Tickets : " + str(show["available_tickets"]) + "\n")
        else:
            msg += "Note: show no longer exists, tickets not restored.\n"
        msg += "Refund Amount     : RM " + f"{booking['total_amt']:.2f}"

        messagebox.showinfo("Booking Cancelled!!", msg)
        self.booking_id_entry.delete(0, tk.END)
        self.booking_list()


def open_cancel_booking():
    window = tk.Toplevel()
    window.title("Booking Cancellation")
    window.geometry("850x480")
    CancelBookFrame(window).pack(fill="both", expand=True)


# ==========================================
# TEMPORARY TESTING
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Cancellation GUI Test")
    root.geometry("400x200")
    tk.Button(root, text="Open Booking Cancellation",
              command=open_cancel_booking).pack(pady=60)
    root.mainloop()
