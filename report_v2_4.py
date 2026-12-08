# Module 4: Payment & Sales Management
# Student Name: Sit Wei Yi （26WMD02192）

import tkinter as tk
from tkinter import messagebox
import json
import os

import show_registration_gui
import ticket_booking_gui as ticket_booking

FILENAME = "receipts.json"


def load_records(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as file:
        records = json.load(file)
    return records


def save_records(filename, records):
    with open(filename, "w") as file:
        json.dump(records, file, indent=4)


class Receipt:
    def __init__(self, receipt_id, booking_id, cust_name, show_title,
                 quantity, unit_price, subtotal, discount, final_payable,
                 payment_method, is_deleted=False, cancel_reason=""):
        self.receipt_id = receipt_id
        self.booking_id = booking_id
        self.cust_name = cust_name
        self.show_title = show_title
        self.quantity = quantity
        self.unit_price = unit_price
        self.subtotal = subtotal
        self.discount = discount
        self.final_payable = final_payable
        self.payment_method = payment_method
        self.is_deleted = is_deleted
        self.cancel_reason = cancel_reason

    def summary_line(self):
        if self.is_deleted:
            if self.cancel_reason == "Cancelled":
                name_col = "[CANCELLED] " + self.receipt_id + " " + self.cust_name
            else:
                name_col = "[VOID] " + self.receipt_id + " " + self.cust_name
        else:
            name_col = self.receipt_id + " - " + self.cust_name
        return "{:<20} RM {:>7.2f}".format(name_col[:20], self.final_payable)

    def details(self):
        if self.is_deleted:
            if self.cancel_reason == "Cancelled":
                status_str = "Cancelled"
            else:
                status_str = "Voided (Soft Deleted)"
        else:
            status_str = "Active"

        return ("----------------------------------------\n"
                "      STAGE SHOW OFFICIAL RECEIPT       \n"
                "----------------------------------------\n"
                "Receipt ID     : " + self.receipt_id + "\n"
                "Booking ID     : " + self.booking_id + "\n"
                "Status         : " + status_str + "\n"
                "Customer Name  : " + self.cust_name + "\n"
                "Show Title     : " + self.show_title + "\n"
                "Ticket Price   : RM {:.2f}\n".format(self.unit_price) +
                "Quantity       : " + str(self.quantity) + "\n"
                "----------------------------------------\n"
                "Subtotal       : RM {:.2f}\n".format(self.subtotal) +
                "Discount (10%) : -RM {:.2f}\n".format(self.discount) +
                "----------------------------------------\n"
                "TOTAL PAYABLE  : RM {:.2f}\n".format(self.final_payable) +
                "Payment Method : " + self.payment_method + "\n")

    def to_dict(self):
        return {
            "receipt_id": self.receipt_id,
            "booking_id": self.booking_id,
            "cust_Name": self.cust_name,
            "show_title": self.show_title,
            "quantity": self.quantity,
            "unit_price": self.unit_price,
            "subtotal": self.subtotal,
            "discount": self.discount,
            "final_payable": self.final_payable,
            "payment_method": self.payment_method,
            "is_deleted": self.is_deleted,
            "cancel_reason": self.cancel_reason
        }


def get_shows():
    if len(show_registration_gui.shows) > 0:
        return show_registration_gui.shows
    if os.path.exists("shows.json"):
        return load_records("shows.json")
    return []


def get_bookings():
    if len(ticket_booking.bookings) > 0:
        return ticket_booking.bookings
    if os.path.exists("bookings.json"):
        return load_records("bookings.json")
    return []


def find_booking(booking_id):
    for bk in get_bookings():
        if bk["booking_id"].lower() == booking_id.lower():
            return bk
    return None


def find_show(show_id):
    for show in get_shows():
        if show["show_id"].lower() == show_id.lower():
            return show
    return None


class ReportPage:
    def __init__(self, window):
        self.window = window
        self.window.title("Payment & Sales Management")
        self.window.geometry("800x560")
        self.window.configure(bg="#111827")

        self.receipts = []
        self.current_list = []
        self.view_trash = False

        # Header Banner
        header_frame = tk.Frame(self.window, bg="#030712", pady=9)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="PAYMENT & SALES MANAGEMENT",
                 font=("Arial", 12, "bold"), bg="#030712", fg="#f9fafb").pack()

        # Receipt Card
        top_card = tk.Frame(self.window, bg="#1f2937", padx=15, pady=12)
        top_card.pack(fill="x", padx=16, pady=(12, 8))

        tk.Label(top_card, text="NEW RECEIPT", font=("Arial", 10, "bold"),
                 bg="#1f2937", fg="#60a5fa").grid(row=0, column=0, columnspan=7, sticky="w", pady=(0, 8))

        tk.Label(top_card, text="Booking ID:", font=("Arial", 10, "bold"),
                 bg="#1f2937", fg="#ffffff").grid(row=1, column=0, padx=(0, 6), sticky="w")
        self.bk_entry = tk.Entry(top_card, width=15, font=("Arial", 10, "bold"),
                                 bg="#374151", fg="#ffffff")
        self.bk_entry.grid(row=1, column=1, padx=(0, 15))

        tk.Label(top_card, text="Payment Method:", font=("Arial", 10, "bold"),
                 bg="#1f2937", fg="#ffffff").grid(row=1, column=2, padx=(0, 6), sticky="w")

        self.pm_var = tk.StringVar()
        self.pm_var.set("Cash")

        tk.Radiobutton(top_card, text="Cash", variable=self.pm_var, value="Cash",
                       font=("Arial", 10), bg="#1f2937", fg="#ffffff", selectcolor="#111827",
                       activebackground="#1f2937", activeforeground="#ffffff").grid(row=1, column=3, padx=4)
        tk.Radiobutton(top_card, text="Card", variable=self.pm_var, value="Card",
                       font=("Arial", 10), bg="#1f2937", fg="#ffffff", selectcolor="#111827",
                       activebackground="#1f2937", activeforeground="#ffffff").grid(row=1, column=4, padx=4)
        tk.Radiobutton(top_card, text="E-Wallet", variable=self.pm_var, value="E-Wallet",
                       font=("Arial", 10), bg="#1f2937", fg="#ffffff", selectcolor="#111827",
                       activebackground="#1f2937", activeforeground="#ffffff").grid(row=1, column=5, padx=(4, 15))

        tk.Button(top_card, text="Generate Receipt", font=("Arial", 10, "bold"),
                  bg="#16a34a", fg="#ffffff", padx=12, pady=3,
                  command=self.add_receipt).grid(row=1, column=6)

        # Two box for Receipt List & Receipt Preview
        mid_frame = tk.Frame(self.window, bg="#111827")
        mid_frame.pack(fill="both", expand=True, padx=16, pady=4)

        # Receipt List
        left_card = tk.Frame(mid_frame, bg="#1f2937", padx=12, pady=10)
        left_card.pack(side="left", fill="both", expand=True, padx=(0, 8))

        self.list_label = tk.Label(left_card, text="RECEIPT LIST", font=("Arial", 10, "bold"),
                                   bg="#1f2937", fg="#60a5fa")
        self.list_label.pack(anchor="w", pady=(0, 6))

        header_text = "{:<20} {:>10}".format("Receipt", "Amount")
        tk.Label(left_card, text=header_text, font=("Consolas", 10, "bold"),
                 bg="#374151", fg="#ffffff", anchor="w", padx=4, pady=4).pack(fill="x")

        self.listbox = tk.Listbox(left_card, width=32, height=11, font=("Consolas", 10),
                                  bg="#0f172a", fg="#ffffff", selectbackground="#2563eb",
                                  selectforeground="#ffffff")
        self.listbox.pack(fill="both", expand=True, pady=(0, 8))
        self.listbox.bind("<<ListboxSelect>>", self.show_details)

        # Buttons
        btn_frame = tk.Frame(left_card, bg="#1f2937")
        btn_frame.pack(fill="x")

        tk.Button(btn_frame, text="Edit Payment", width=16, font=("Arial", 9, "bold"),
                  bg="#64748b", fg="#ffffff", pady=4,
                  command=self.update_payment).grid(row=0, column=0, padx=(0, 4), pady=3)

        self.trash_btn = tk.Button(btn_frame, text="Recycle Bin (0)", width=21,
                                   font=("Arial", 9, "bold"), bg="#334155", fg="#ffffff", pady=4,
                                   command=self.switch_list)
        self.trash_btn.grid(row=0, column=1, padx=(4, 0), pady=3)

        self.soft_btn = tk.Button(btn_frame, text="Void Receipt", width=16, font=("Arial", 9, "bold"),
                                  bg="#d97706", fg="#ffffff", pady=4,
                                  command=self.soft_delete)
        self.soft_btn.grid(row=1, column=0, padx=(0, 4), pady=3)

        tk.Button(btn_frame, text="Delete Permanently", width=21, font=("Arial", 9, "bold"),
                  bg="#dc2626", fg="#ffffff", pady=4,
                  command=self.hard_delete).grid(row=1, column=1, padx=(4, 0), pady=3)

        # Receipt Preview
        right_card = tk.Frame(mid_frame, bg="#1f2937", padx=12, pady=10)
        right_card.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(right_card, text="RECEIPT PREVIEW", font=("Arial", 10, "bold"),
                 bg="#1f2937", fg="#60a5fa").pack(anchor="w", pady=(0, 6))

        self.details_text = tk.Text(right_card, width=42, height=16, font=("Consolas", 10),
                                    bg="#0f172a", fg="#f8fafc", padx=8, pady=8)
        self.details_text.pack(fill="both", expand=True)

        # Bottom Bar
        bottom_frame = tk.Frame(self.window, bg="#111827")
        bottom_frame.pack(fill="x", padx=16, pady=(8, 12))

        tk.Button(bottom_frame, text="Sales Summary Report", font=("Arial", 10, "bold"),
                  bg="#2563eb", fg="#ffffff", pady=6,
                  command=self.view_report).pack(side="left", fill="x", expand=True, padx=(0, 10))

        tk.Button(bottom_frame, text="Close", width=14, font=("Arial", 10, "bold"),
                  bg="#374151", fg="#ffffff", pady=6,
                  command=self.window.destroy).pack(side="right")

        self.load_data()

    def count_deleted(self):
        total = 0
        for r in self.receipts:
            if r.is_deleted:
                total += 1
        return total

    def update_buttons_text(self):
        deleted_num = self.count_deleted()
        if self.view_trash:
            self.list_label.config(text="RECYCLE BIN (RECOVERABLE)", fg="#f87171")
            self.trash_btn.config(text="Back to Receipt List")
            self.soft_btn.config(text="Restore Receipt", bg="#16a34a")
        else:
            self.list_label.config(text="RECEIPT LIST", fg="#60a5fa")
            self.trash_btn.config(text="Recycle Bin (" + str(deleted_num) + ")")
            self.soft_btn.config(text="Void Receipt", bg="#d97706")

    def sync_cancelled_bookings(self):
        changed = False
        for r in self.receipts:
            bk = find_booking(r.booking_id)
            if bk is not None and bk["status"] == "Cancelled":
                if not r.is_deleted or r.cancel_reason != "Cancelled":
                    r.is_deleted = True
                    r.cancel_reason = "Cancelled"
                    changed = True
        if changed:
            self.save_data()

    def load_data(self):
        records = load_records(FILENAME)
        self.receipts = []
        for r in records:
            rc = Receipt(r["receipt_id"], r["booking_id"], r["cust_Name"],
                         r["show_title"], r["quantity"], r["unit_price"],
                         r["subtotal"], r["discount"], r["final_payable"],
                         r["payment_method"], r["is_deleted"],
                         r.get("cancel_reason", ""))
            self.receipts.append(rc)
        self.refresh_list()

    def save_data(self):
        records = []
        for r in self.receipts:
            records.append(r.to_dict())
        save_records(FILENAME, records)

    def refresh_list(self):
        self.sync_cancelled_bookings()
        self.listbox.delete(0, tk.END)
        self.current_list = []

        for r in self.receipts:
            if self.view_trash and r.is_deleted:
                self.current_list.append(r)
                self.listbox.insert(tk.END, r.summary_line())
            elif not self.view_trash and not r.is_deleted:
                self.current_list.append(r)
                self.listbox.insert(tk.END, r.summary_line())

        if len(self.current_list) == 0:
            self.listbox.insert(tk.END, "No record found")

        self.update_buttons_text()

    def get_selected(self):
        selection = self.listbox.curselection()
        if not selection or len(self.current_list) == 0:
            messagebox.showinfo("Info", "Please select a receipt from the list.")
            return None
        return self.current_list[selection[0]]

    def show_details(self, event):
        selection = self.listbox.curselection()
        if not selection or len(self.current_list) == 0:
            return
        selected = self.current_list[selection[0]]

        # if cancelled means cancelled liao
        bk = find_booking(selected.booking_id)
        if bk is not None and bk["status"] == "Cancelled":
            if not selected.is_deleted or selected.cancel_reason != "Cancelled":
                selected.is_deleted = True
                selected.cancel_reason = "Cancelled"
                self.save_data()
                self.refresh_list()

        self.details_text.delete("1.0", tk.END)
        self.details_text.insert(tk.END, selected.details())

    # CREATE
    def add_receipt(self):
        bk_id = self.bk_entry.get().strip()
        if bk_id == "":
            messagebox.showerror("Error", "Please enter a Booking ID.")
            return

        booking = find_booking(bk_id)
        if booking is None:
            messagebox.showerror("Error", "Booking ID not found.")
            return

        if booking["status"] == "Cancelled":
            messagebox.showwarning("Warning", "This booking is already cancelled.")
            return

        for r in self.receipts:
            if r.booking_id.lower() == bk_id.lower() and not r.is_deleted:
                messagebox.showinfo("Notice", "Receipt already exists for this booking.")
                return

        show = find_show(booking["show_id"])
        if show is not None:
            title = show["show_title"]
            price = show["ticket_price"]
        else:
            title = "Unknown Show"
            price = booking["total_amt"] / booking["quantity"]

        qty = booking["quantity"]
        subtotal = booking["total_amt"]
        if qty >= 5:
            discount = subtotal * 0.10
        else:
            discount = 0.0
        total = subtotal - discount

        num = 101
        used_ids = [r.receipt_id for r in self.receipts]
        while ("R" + str(num)) in used_ids:
            num += 1
        rc_id = "R" + str(num)

        new_rc = Receipt(rc_id, booking["booking_id"], booking["cust_Name"],
                         title, qty, price, subtotal, discount, total,
                         self.pm_var.get(), False, "")
        self.receipts.append(new_rc)
        self.save_data()

        self.bk_entry.delete(0, tk.END)
        self.view_trash = False
        self.refresh_list()

        self.details_text.delete("1.0", tk.END)
        self.details_text.insert(tk.END, new_rc.details())
        messagebox.showinfo("Success", "Receipt " + rc_id + " generated!")

    # UPDATE
    def update_payment(self):
        rc = self.get_selected()
        if rc is None:
            return
        if rc.is_deleted:
            messagebox.showwarning("Warning", "Restore this receipt before editing payment.")
            return

        rc.payment_method = self.pm_var.get()
        self.save_data()
        self.refresh_list()
        self.details_text.delete("1.0", tk.END)
        self.details_text.insert(tk.END, rc.details())
        messagebox.showinfo("Updated", "Payment method updated to " + rc.payment_method + "!")

    # change between active list and recycle bin
    def switch_list(self):
        self.view_trash = not self.view_trash
        self.refresh_list()
        self.details_text.delete("1.0", tk.END)

    # soft delete (Void & Restore)
    def soft_delete(self):
        rc = self.get_selected()
        if rc is None:
            return

        if not rc.is_deleted:
            ans = messagebox.askyesno("Confirm", "Void receipt " + rc.receipt_id + "? (Can be restored)")
            if ans:
                rc.is_deleted = True
                rc.cancel_reason = "Void"
                self.save_data()
                self.refresh_list()
                self.details_text.delete("1.0", tk.END)
        else:
            bk = find_booking(rc.booking_id)
            if bk is not None and bk["status"] == "Cancelled":
                messagebox.showwarning("Warning", "Cannot restore receipt because booking " + rc.booking_id + " is cancelled.")
                return
            rc.is_deleted = False
            rc.cancel_reason = ""
            self.save_data()
            self.refresh_list()
            self.details_text.delete("1.0", tk.END)
            messagebox.showinfo("Restored", "Receipt " + rc.receipt_id + " restored!")

    # hard delete (Delete Permanently)
    def hard_delete(self):
        rc = self.get_selected()
        if rc is None:
            return

        ans = messagebox.askyesno("Warning", "Delete " + rc.receipt_id + " permanently? Cannot undo!")
        if ans:
            self.receipts.remove(rc)
            self.save_data()
            self.refresh_list()
            self.details_text.delete("1.0", tk.END)
            messagebox.showinfo("Deleted", "Receipt deleted permanently.")

    # SALES REPORT
    def view_report(self):
        rep_win = tk.Toplevel(self.window)
        rep_win.title("Sales Summary Report")
        rep_win.geometry("600x440")
        rep_win.configure(bg="#111827")

        tk.Label(rep_win, text="SALES SUMMARY REPORT", font=("Arial", 11, "bold"),
                 bg="#030712", fg="#ffffff", pady=8).pack(fill="x")

        text_box = tk.Text(rep_win, width=64, height=21, font=("Consolas", 10),
                           bg="#0f172a", fg="#f8fafc", padx=12, pady=10)
        text_box.pack(padx=15, pady=15, fill="both", expand=True)

        shows = get_shows()
        bookings = get_bookings()

        total_bk = len(bookings)
        confirmed_bk = 0
        cancelled_bk = 0
        sold_tickets = 0
        revenue = 0.0

        show_map = {}
        for s in shows:
            show_map[s["show_id"]] = [s["show_title"], 0, s["available_tickets"], 0.0]

        for b in bookings:
            if b["status"] == "Confirmed":
                confirmed_bk += 1
                sold_tickets += b["quantity"]
                revenue += b["total_amt"]
                sid = b["show_id"]
                if sid in show_map:
                    show_map[sid][1] += b["quantity"]
                    show_map[sid][3] += b["total_amt"]
            elif b["status"] == "Cancelled":
                cancelled_bk += 1

        left_tickets = 0
        for s in shows:
            left_tickets += s["available_tickets"]

        output = "========================================================\n"
        output += "Total Bookings       : " + str(total_bk) + "\n"
        output += "Confirmed Bookings   : " + str(confirmed_bk) + "\n"
        output += "Cancelled Bookings   : " + str(cancelled_bk) + "\n"
        output += "Total Tickets Sold   : " + str(sold_tickets) + "\n"
        output += "Remaining Tickets    : " + str(left_tickets) + "\n"
        output += "Total Revenue        : RM {:.2f}\n".format(revenue)
        output += "--------------------------------------------------------\n"
        output += "{:<8} {:<20} {:<6} {:<6} {:>12}\n".format("ID", "Show Title", "Sold", "Left", "Revenue(RM)")
        output += "--------------------------------------------------------\n"

        for sid in show_map:
            info = show_map[sid]
            output += "{:<8} {:<20} {:<6} {:<6} {:>12.2f}\n".format(
                sid, info[0][:18], info[1], info[2], info[3]
            )

        output += "========================================================\n"
        text_box.insert(tk.END, output)


def reportMenu(master=None):
    if master is None:
        root = tk.Tk()
        ReportPage(root)
        root.mainloop()
    else:
        sub_win = tk.Toplevel(master)
        ReportPage(sub_win)


if __name__ == "__main__":
    if len(show_registration_gui.shows) == 0:
        show_registration_gui.shows.append({
            "show_id": "S001", "show_title": "Hamilton",
            "show_date": "12/12/2026", "show_time": "8:30",
            "ticket_price": 80.0, "available_tickets": 45
        })
    if len(ticket_booking.bookings) == 0:
        ticket_booking.bookings.append({
            "booking_id": "B501", "show_id": "S001",
            "cust_Name": "Alice", "quantity": 5,
            "total_amt": 400.0, "status": "Confirmed"
        })
        ticket_booking.bookings.append({
            "booking_id": "B502", "show_id": "S001",
            "cust_Name": "Bob", "quantity": 2,
            "total_amt": 160.0, "status": "Confirmed"
        })
    reportMenu()
