
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# ==========================================
# SHOW REGISTRATION GUI
# ==========================================

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shows.json")


def load_shows():
    """Load show records from shows.json."""
    if not os.path.exists(FILENAME):
        return []

    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            records = json.load(file)

        if isinstance(records, list):
            return records

        return []
    except (json.JSONDecodeError, OSError):
        return []


def save_shows():
    """Save the current show records to shows.json."""
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            json.dump(shows, file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        messagebox.showerror("File Error", "Unable to save shows.json: " + str(error))
        return False


shows = load_shows()

def open_show_registration():

    for show in shows:
        show["show_id"] = show["show_id"].upper()
    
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
    i = 0

    for label in labels:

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
        i = i + 1

    # ======================================
    # GET FORM DATA
    # ======================================

    def get_form_data():

        show_id = entries["Show ID"].get().strip().upper()
        show_title = entries["Show Title"].get().strip()
        show_date = entries["Show Date (DD/MM/YYYY)"].get().strip()
        show_time = entries["Show Time (HH:MM)"].get().strip()
        ticket_price = entries["Ticket Price (RM)"].get().strip()
        available_tickets = entries["Available Tickets"].get().strip()

        if show_id == "" or show_title == "" or show_date == "" or show_time == "" or ticket_price == "" or available_tickets == "":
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

        data = {
            "show_id": show_id,
            "show_title": show_title,
            "show_date": show_date,
            "show_time": show_time,
            "ticket_price": ticket_price,
            "available_tickets": available_tickets,
            "status": "Active"
        }

        return data

    # ======================================
    # CLEAR FORM
    # ======================================

    def clear_form():

        for label in labels:
            entries[label].delete(0, tk.END)

        selected_show_id.set("")

    # ======================================
    # REFRESH TABLE
    # ======================================

    def refresh_table(show_list=None):

        for item in table.get_children():
            table.delete(item)

        if show_list is None:
            show_list = shows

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

        for show in shows:

            if show["show_id"].upper() == data["show_id"]:
                messagebox.showerror(
                    "Error",
                    "Show ID Already Exists!"
                )
                return

        shows.append(data)
        save_shows()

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

        active_shows = []

        for show in shows:
            if show["status"] == "Active":
                active_shows.append(show)

        refresh_table(active_shows)

    # ======================================
    # SEARCH SHOW (READ)
    # ======================================

    def search_show():

        search_id = entries["Show ID"].get().strip().upper()
        search_title = entries["Show Title"].get().strip().lower()
        search_date = entries["Show Date (DD/MM/YYYY)"].get().strip()
        search_time = entries["Show Time (HH:MM)"].get().strip()
        search_price = entries["Ticket Price (RM)"].get().strip()
        search_tickets = entries["Available Tickets"].get().strip()
        
        if search_id == "" and search_title == "" and search_date == "" and search_time == "" and search_price == "" and search_tickets == "":
            messagebox.showwarning(
                "Warning",
                "Please enter at least one field to search!"
            )
            return

        found_shows = []

        for show in shows:

            match = True

            if search_id != "" and show["show_id"] != search_id:
                match = False

            if search_title != "" and search_title not in show["show_title"].lower():
                match = False

            if search_date != "" and search_date != show["show_date"]:
                match = False

            if search_time != "" and search_time != show["show_time"]:
                match = False

            if search_price != "":
                try:
                    if float(search_price) != show["ticket_price"]:
                        match = False
                except ValueError:
                    messagebox.showwarning(
                        "Warning",
                        "Please enter a valid ticket price!"
                    )
                    return

            if search_tickets != "":
                try:
                    if int(search_tickets) != show["available_tickets"]:
                        match = False
                except ValueError:
                    messagebox.showwarning(
                        "Warning",
                        "Please enter a valid ticket quantity!"
                    )
                    return

            if match:
                found_shows.append(show)

        if len(found_shows) > 0:

            refresh_table(found_shows)

            if len(found_shows) == 1:
                select_show(found_shows[0])

            messagebox.showinfo(
                "Found",
                str(len(found_shows)) + " show(s) found!"
            )

        else:
            refresh_table([])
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

        selected_show_id.set(show["show_id"].upper())

    def on_table_select(event):

        selection = table.selection()

        if len(selection) == 0:
            return

        values = table.item(selection[0], "values")
        show_id = values[0]

        for show in shows:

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

        for show in shows:

            if show["show_id"].upper() == old_id.upper():

                if show["status"] != "Active":
                    messagebox.showerror(
                        "Error",
                        "Cannot Update a Deleted Show!"
                    )
                    return

                if data["show_id"] != old_id.upper():
                    for other in shows:
                        if other["show_id"] == data["show_id"]:
                            messagebox.showerror(
                                "Error",
                                "Show ID Already Exists!"
                            )
                            return

                show["show_id"] = data["show_id"]
                show["show_title"] = data["show_title"]
                show["show_date"] = data["show_date"]
                show["show_time"] = data["show_time"]
                show["ticket_price"] = data["ticket_price"]
                show["available_tickets"] = data["available_tickets"]
                show["status"] = data["status"]
                save_shows()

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

        show_id = selected_show_id.get().upper()

        if show_id == "":
            messagebox.showwarning(
                "Warning",
                "Please select a show first!"
            )
            return

        for show in shows:

            if show["show_id"] == show_id.upper():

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
                    save_shows()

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
                        shows.remove(show)
                        save_shows()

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

        deleted_shows = []

        for show in shows:
            if show["status"] == "Deleted":
                deleted_shows.append(show)

        refresh_table(deleted_shows)

    # ======================================
    # RESTORE SHOW
    # ======================================

    def restore_show():

        show_id = selected_show_id.get().upper()

        if show_id == "":
            messagebox.showwarning(
                "Warning",
                "Please select a deleted show first!"
            )
            return

        for show in shows:

            if show["show_id"] == show_id.upper():

                if show["status"] == "Deleted":

                    confirm = messagebox.askyesno(
                        "Restore Show",
                        "Restore this show?"
                    )

                    if confirm:
                        show["status"] = "Active"
                        save_shows()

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

    i = 0

    for button in buttons:

        tk.Button(
            button_frame,
            text=button[0],
            width=14,
            command=button[1]
        ).grid(
            row=i // 4,
            column=i % 4,
            padx=5,
            pady=5
        )

        i = i + 1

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
