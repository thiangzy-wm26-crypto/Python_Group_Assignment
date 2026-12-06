
import tkinter as tk
from tkinter import ttk, messagebox
import show_registration


# ==========================================
# SHOW REGISTRATION GUI
# ==========================================

def open_show_registration():

    window = tk.Toplevel()
    window.title("Show Registration & Management")
    window.geometry("1100x650")

    selected_show_id = tk.StringVar()

    # ======================================
    # TITLE
    # ======================================

    title = tk.Label(
        window,
        text="SHOW REGISTRATION & MANAGEMENT",
        font=("Arial", 20, "bold")
    )
    title.pack(pady=15)

    # ======================================
    # SHOW INFORMATION
    # ======================================

    form = tk.LabelFrame(
        window,
        text="Show Information",
        padx=15,
        pady=10
    )
    form.pack(fill="x", padx=20, pady=10)

    labels = [
        "Show ID",
        "Show Title",
        "Show Date (DD/MM/YYYY)",
        "Show Time (HH:MM)",
        "Ticket Price (RM)",
        "Available Tickets"
    ]

    entries = {}

    for i, label in enumerate(labels):

        tk.Label(form, text=label).grid(
            row=i // 2,
            column=(i % 2) * 2,
            padx=8,
            pady=8,
            sticky="w"
        )

        entry = tk.Entry(form, width=25)
        entry.grid(
            row=i // 2,
            column=(i % 2) * 2 + 1,
            padx=8,
            pady=8
        )

        entries[label] = entry

    # ======================================
    # GET FORM DATA
    # ======================================

    def get_form_data():

        show_id = entries["Show ID"].get().strip()
        show_title = entries["Show Title"].get().strip()
        show_date = entries["Show Date (DD/MM/YYYY)"].get().strip()
        show_time = entries["Show Time (HH:MM)"].get().strip()
        ticket_price = entries["Ticket Price (RM)"].get().strip()
        available_tickets = entries["Available Tickets"].get().strip()

        if not all([
            show_id,
            show_title,
            show_date,
            show_time,
            ticket_price,
            available_tickets
        ]):
            messagebox.showerror(
                "Error",
                "Please fill in all fields!"
            )
            return None

        try:
            ticket_price = float(ticket_price)
            available_tickets = int(available_tickets)

            if ticket_price <= 0 or available_tickets <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid price and ticket quantity!"
            )
            return None

        return {
            "show_id": show_id,
            "show_title": show_title,
            "show_date": show_date,
            "show_time": show_time,
            "ticket_price": ticket_price,
            "available_tickets": available_tickets,
            "status": "Active"
        }

    # ======================================
    # CLEAR FORM
    # ======================================

    def clear_form():

        for entry in entries.values():
            entry.delete(0, tk.END)

        selected_show_id.set("")

    # ======================================
    # REFRESH TABLE
    # ======================================

    def refresh_table(show_list=None):

        for item in table.get_children():
            table.delete(item)

        if show_list is None:
            show_list = show_registration.shows

        for show in show_list:

            table.insert(
                "",
                tk.END,
                values=(
                    show["show_id"],
                    show["show_title"],
                    show["show_date"],
                    show["show_time"],
                    "{:.2f}".format(show["ticket_price"]),
                    show["available_tickets"],
                    show["status"]
                )
            )

    # ======================================
    # REGISTER SHOW (CREATE)
    # ======================================

    def register_show():

        data = get_form_data()

        if data is None:
            return

        for show in show_registration.shows:

            if show["show_id"] == data["show_id"]:
                messagebox.showerror(
                    "Error",
                    "Show ID Already Exists!"
                )
                return

        show_registration.shows.append(data)

        messagebox.showinfo(
            "Success",
            "Show Registered Successfully!"
        )

        refresh_table()
        clear_form()

    # ======================================
    # VIEW ACTIVE SHOWS (READ)
    # ======================================

    def view_active_shows():

        active_shows = [
            show for show in show_registration.shows
            if show["status"] == "Active"
        ]

        refresh_table(active_shows)

    # ======================================
    # SEARCH SHOW (READ)
    # ======================================

    def search_show():

        search_id = entries["Show ID"].get().strip()

        if search_id == "":
            messagebox.showwarning(
                "Warning",
                "Please enter Show ID to search!"
            )
            return

        for show in show_registration.shows:

            if show["show_id"] == search_id:

                refresh_table([show])
                select_show(show)

                messagebox.showinfo(
                    "Found",
                    "Show Found!"
                )
                return

        messagebox.showerror(
            "Not Found",
            "Show Not Found!"
        )

    # ======================================
    # SELECT SHOW FROM TABLE
    # ======================================

    def select_show(show):

        clear_form()

        entries["Show ID"].insert(0, show["show_id"])
        entries["Show Title"].insert(0, show["show_title"])
        entries["Show Date (DD/MM/YYYY)"].insert(0, show["show_date"])
        entries["Show Time (HH:MM)"].insert(0, show["show_time"])
        entries["Ticket Price (RM)"].insert(0, str(show["ticket_price"]))
        entries["Available Tickets"].insert(0, str(show["available_tickets"]))

        selected_show_id.set(show["show_id"])

    def on_table_select(event):

        selection = table.selection()

        if not selection:
            return

        values = table.item(selection[0], "values")
        show_id = values[0]

        for show in show_registration.shows:

            if show["show_id"] == show_id:
                select_show(show)
                return

    # ======================================
    # UPDATE SHOW (UPDATE)
    # ======================================

    def update_show():

        old_id = selected_show_id.get()

        if old_id == "":
            messagebox.showwarning(
                "Warning",
                "Please select a show from the table first!"
            )
            return

        data = get_form_data()

        if data is None:
            return

        for show in show_registration.shows:

            if show["show_id"] == old_id:

                if show["status"] != "Active":
                    messagebox.showerror(
                        "Error",
                        "Cannot Update a Deleted Show!"
                    )
                    return

                if data["show_id"] != old_id:
                    for other in show_registration.shows:
                        if other["show_id"] == data["show_id"]:
                            messagebox.showerror(
                                "Error",
                                "Show ID Already Exists!"
                            )
                            return

                show.update(data)

                messagebox.showinfo(
                    "Success",
                    "Show Updated Successfully!"
                )

                refresh_table()
                clear_form()
                return

        messagebox.showerror(
            "Error",
            "Show Not Found!"
        )

    # ======================================
    # DELETE SHOW
    # ======================================

    def delete_show():

        show_id = selected_show_id.get()

        if show_id == "":
            messagebox.showwarning(
                "Warning",
                "Please select a show first!"
            )
            return

        for show in show_registration.shows:

            if show["show_id"] == show_id:

                if show["status"] != "Active":
                    messagebox.showwarning(
                        "Warning",
                        "Show Is Already Deleted!"
                    )
                    return

                choice = messagebox.askyesnocancel(
                    "Delete Show",
                    "Yes = Soft Delete\nNo = Hard Delete\nCancel = Back"
                )

                if choice is True:

                    show["status"] = "Deleted"

                    messagebox.showinfo(
                        "Success",
                        "Show Soft Deleted Successfully!"
                    )

                elif choice is False:

                    confirm = messagebox.askyesno(
                        "Confirm",
                        "Permanently delete this show?"
                    )

                    if confirm:
                        show_registration.shows.remove(show)

                        messagebox.showinfo(
                            "Success",
                            "Show Permanently Deleted!"
                        )

                refresh_table()
                clear_form()
                return

        messagebox.showerror(
            "Error",
            "Show Not Found!"
        )

    # ======================================
    # VIEW DELETED SHOWS
    # ======================================

    def view_deleted_shows():

        deleted_shows = [
            show for show in show_registration.shows
            if show["status"] == "Deleted"
        ]

        refresh_table(deleted_shows)

    # ======================================
    # RESTORE SHOW
    # ======================================

    def restore_show():

        show_id = selected_show_id.get()

        if show_id == "":
            messagebox.showwarning(
                "Warning",
                "Please select a deleted show first!"
            )
            return

        for show in show_registration.shows:

            if show["show_id"] == show_id:

                if show["status"] == "Deleted":

                    confirm = messagebox.askyesno(
                        "Restore Show",
                        "Restore this show?"
                    )

                    if confirm:
                        show["status"] = "Active"

                        messagebox.showinfo(
                            "Success",
                            "Show Restored Successfully!"
                        )

                else:
                    messagebox.showwarning(
                        "Warning",
                        "This Show Is Already Active!"
                    )

                refresh_table()
                clear_form()
                return

        messagebox.showerror(
            "Error",
            "Show Not Found!"
        )

    # ======================================
    # BUTTONS
    # ======================================

    button_frame = tk.Frame(window)
    button_frame.pack(pady=10)

    buttons = [
        ("Register", register_show),
        ("View Active", view_active_shows),
        ("Search", search_show),
        ("Update", update_show),
        ("Delete", delete_show),
        ("View Deleted", view_deleted_shows),
        ("Restore", restore_show),
        ("Clear", clear_form)
    ]

    for i, (text, command) in enumerate(buttons):

        tk.Button(
            button_frame,
            text=text,
            width=14,
            command=command
        ).grid(
            row=i // 4,
            column=i % 4,
            padx=5,
            pady=5
        )

    # ======================================
    # SHOW TABLE
    # ======================================

    table_frame = tk.LabelFrame(
        window,
        text="Show List",
        padx=10,
        pady=10
    )
    table_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    columns = (
        "ID",
        "Title",
        "Date",
        "Time",
        "Price",
        "Tickets",
        "Status"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:

        table.heading(column, text=column)
        table.column(column, width=130)

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(yscrollcommand=scrollbar.set)

    table.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    table.bind(
        "<<TreeviewSelect>>",
        on_table_select
    )

    refresh_table()


# ==========================================
# TEMPORARY TESTING
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()
    root.title("Show Registration GUI Test")
    root.geometry("400x200")

    tk.Label(
        root,
        text="Show Registration & Management",
        font=("Arial", 14, "bold")
    ).pack(pady=30)

    tk.Button(
        root,
        text="Open Show Registration",
        command=open_show_registration
    ).pack(pady=10)

    root.mainloop()
