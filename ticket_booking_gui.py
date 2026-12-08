import tkinter as tk
from tkinter import messagebox
import json
import os

import show_registration

FILENAME= "bookings.json"

def load_bookings():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []
def save_bookings():
    with open(FILENAME, "w") as f:
        json.dump(bookings, f, indent= 4)
    
bookings = load_bookings()
bookingCount = {"booking": 500}

for b in bookings:
    try:
        num = int(b["booking_id"][1:])
        if num > bookingCount["booking"]:
            bookingCount["booking"] = num
    except(ValueError, KeyError):
        pass
        

class TicketBookFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

    #!!Add BG later!! (maybe)
    #->Title
        title= tk.Label(self, text= "==Ticket Booking==",
                        font=("Arial Black", 12))
        title.pack(padx= 10, pady= (0,8))
    #->Table
        self.show_listbox= tk.Listbox(self, height= 8, width= 80, font= ("Courier", 10))
        self.show_listbox.pack(padx= 10, pady= 5)
    #->Form
        form= tk.LabelFrame(self, text= "Book Tickets", padx= 10, pady= 10)
        form.pack(fill= "x", padx= 10, pady= 5)

    #->ShowID
        tk.Label(form, text= "Show ID:").grid(row= 0, column= 0, sticky= tk.W+tk.E,
                                              padx= 5, pady= 5)
        self.show_id_entry= tk.Entry(form, width= 10)
        self.show_id_entry.grid(row= 0, column= 1, padx= 5, pady= 5)
    #->Quantity
        tk.Label(form, text= "Quantity:").grid(row= 0, column= 2, sticky= tk.W+tk.E,
                                               padx= 5, pady= 5)
        self.qty_entry= tk.Entry(form, width= 10)
        self.qty_entry.grid(row= 0, column= 3, padx= 5, pady= 5)
    #->CustName
        tk.Label(form, text= "Customer Name:").grid(row= 0, column= 4, sticky= tk.W+tk.E,
                                                    padx= 5, pady= 5)
        self.name_entry= tk.Entry(form, width= 10)
        self.name_entry.grid(row= 0, column= 5, padx= 5, pady= 5)


        def show_list():
            self.show_listbox.delete(0, tk.END)
            for s in show_registration.shows:
                if s.get("status", "Active") != "Active":
                    continue
                line= f"{s['show_id']} | {s['show_title']} | {s['show_date']} | {s['show_time']} |RM{s['ticket_price']:.2f} | Left: {s['available_tickets']}"
                self.show_listbox.insert(tk.END, line)

        def find_show(show_id):
            for s in show_registration.shows:
                if s["show_id"].lower() == show_id.lower():
                    return s
            return None

        def book_tickets():
            show_id = self.show_id_entry.get().strip()
            qty_str = self.qty_entry.get().strip()
            name = self.name_entry.get().strip()

            if len(show_registration.shows)== 0:
                messagebox.showwarning("Error","!NO CURRENT SHOWS AVAILABLE!")
                return

            show= find_show(show_id)
            if show is None:
                messagebox.showerror("Error", "Invalid Show ID... Please try again.")
                return
            if show.get("status", "Active") != "Active":
                messagebox.showerror("Error", "Show is currently Not Active.")
                return
            
            if not qty_str.isdigit():
                messagebox.showerror("Error", "Please Enter a Valid Quantity!")
                return
            qty = int(qty_str)
            if qty <= 0:
                messagebox.showerror("Error", "Quantity Must At Least be 1!")
                return
            if qty > show["available_tickets"]:
                messagebox.showerror(
                    "Not Enough Tickets",
                    f"Sorry, we don't have enough tickets, only {show['available_tickets']} left!")
                return

            if name == "":
                messagebox.showerror("Error", "This Cannot be Empty! Please fill it in.")
                return

        #>>Create Booking
            bookingCount["booking"] += 1
            booking_id = "B" + str(bookingCount["booking"])
            total = qty*show["ticket_price"]

            bookings.append({ "booking_id": booking_id, "show_id": show["show_id"],
                              "cust_Name": name, "quantity": qty, "total_amt": total,
                              "status": "Confirmed",})
            save_bookings()

        #>>Update Inventory
            show["available_tickets"] -=qty
            messagebox.showinfo("Booking Successful!!",
                                "Booking ID : " + booking_id + "\n" +
                                "Show       : " + show["show_title"] + "\n" +
                                "Quantity   : " + str(qty) + "\n" +
                                "Total      : RM " + f"{total:.2f}")
            self.show_id_entry.delete(0, tk.END)
            self.qty_entry.delete(0, tk.END)
            self.name_entry.delete(0, tk.END)
            show_list()
                                
        #=>>Buttons!!
        tk.Button(form, text= "Book Tickets", command= book_tickets).grid(row= 0, column= 6, padx= 10)
        tk.Button(self, text= "Refresh Shows", command= show_list).pack(pady= 5)
        show_list()


#Test DATA// Delete Before Merging!!
if __name__ == "__main__":
    show_registration.shows.append({"show_id": "S001", "show_title": "Hamilton",
                                    "show_date": "12/12/2026", "show_time": "8:30", "ticket_price": 80,
                                    "available_tickets": 50, "status": "Active"})
#Test DATA^^^-------

    root = tk.Tk()
    root.title("Ticket Booking GUI Test")
    root.geometry("850x480")
    TicketBookFrame(root).pack(fill="both", expand=True)
    root.mainloop()
    open_ticket_booking()
