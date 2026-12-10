import tkinter as tk
from tkinter import messagebox
import json
import os

import show_registration_gui

FILENAME= os.path.join(os.path.dirname(os.path.abspath(__file__)), "bookings.json")

def load_bookings():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []
    
def save_bookings():
    with open(FILENAME, "w") as f:
        json.dump(bookings, f, indent= 4)
        
bookings = load_bookings()
bookingCount= {"booking": 500}
for b in bookings:
    try:
        num = int(b["booking_id"][1:])
        if num > bookingCount["booking"]:
            bookingCount["booking"] = num
    except(ValueError, KeyError):
        pass   

class TicketBookFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg= "#111827")

    #->Title
        title= tk.Label(self, text= "==Ticket Booking==",
                        font=("Arial", 12, "bold"), bg= "#030712", fg= "#f9fafb", pady= 9)
        title.pack(padx= 10, pady= (0,8))
    #->Table
        self.show_listbox= tk.Listbox(self, height= 8, width= 80, font= ("Courier", 10),
                                      bg= "#0f172a", fg= "#ffffff",
                                      selectbackground= "#2563eb", selectforeground= "#ffffff")
        self.show_listbox.pack(padx= 10, pady= 5)
    #->Form
        form= tk.LabelFrame(self, text= "Book Tickets", padx= 10, pady= 10,
                            font=("Arial", 10, "bold"), bg= "#1f2937", fg= "#60a5fa")
        form.pack(fill= "x", padx= 10, pady= 5)

    #->ShowID
        tk.Label(form, text= "Show ID:", font= ("Arial", 10, "bold"),
                 bg= "#1f2937", fg= "#ffffff").grid(row= 0, column= 0, sticky= tk.W+tk.E,
                                                    padx= 5, pady= 5)
        self.show_id_entry= tk.Entry(form, width= 10, font= ("Arial", 10, "bold"),
                                     bg= "#374151", fg= "#ffffff", insertbackground= "#ffffff")
        self.show_id_entry.grid(row= 0, column= 1, padx= 5, pady= 5)
    #->Quantity
        tk.Label(form, text= "Quantity:", font= ("Arial", 10, "bold"),
                 bg= "#1f2937", fg= "#ffffff").grid(row= 0, column= 2, sticky= tk.W+tk.E,
                                                    padx= 5, pady= 5)
        self.qty_entry= tk.Entry(form, width= 10, font= ("Arial", 10, "bold"),
                                 bg= "#374151", fg= "#ffffff", insertbackground= "#ffffff")
        self.qty_entry.grid(row= 0, column= 3, padx= 5, pady= 5)
    #->CustName
        tk.Label(form, text= "Customer Name:", font= ("Arial", 10, "bold"),
        bg= "#1f2937", fg= "#ffffff").grid(row= 0, column= 4, sticky= tk.W+tk.E,
                                           padx= 5, pady= 5)
        self.name_entry= tk.Entry(form, width= 15, font= ("Arial", 10, "bold"),
                                  bg= "#374151", fg= "#ffffff", insertbackground= "#ffffff")
        self.name_entry.grid(row= 0, column= 5, padx= 5, pady= 5)
    #->SearchShows
        search_form= tk.LabelFrame(self, text= "Search Shows", padx= 10, pady= 10,
                                   font= ("Arial", 10, "bold"), bg= "#1f2937", fg= "#60a5fa")
        search_form.pack(fill= "x", padx= 10, pady= 5)

        tk.Label(search_form, text= "Show ID / Title / Date:", font= ("Arial", 10, "bold"),
                 bg= "#1f2937", fg= "#ffffff").grid(row= 0, column= 0, padx= 5, pady= 5)
        self.search_entry= tk.Entry(search_form, width= 25, font= ("Arial", 10, "bold"),
                                    bg= "#374151", fg= "#ffffff", insertbackground= "#ffffff")
        self.search_entry.grid(row= 0, column= 1, padx= 5, pady= 5)
    #->BookingBox
        self.booking_box= tk.LabelFrame(self, text= "All Bookings", padx= 10, pady= 5,
                                        font= ("Arial", 10, "bold"), bg= "#1f2937", fg= "#60a5fa")
        self.booking_listbox= tk.Listbox(self.booking_box, width= 32, font= ("Courier", 10),
                                         bg= "#0f172a", fg= "#ffffff", selectbackground= "#2563eb", selectforeground= "#ffffff")
        self.booking_listbox.pack(fill= "both", expand= True)
        
        def show_list():
            self.show_listbox.delete(0, tk.END)
            for s in show_registration_gui.shows:
                if s.get("status", "Active") != "Active":
                    continue
                line= f"{s['show_id']} | {s['show_title']} | {s['show_date']} | {s['show_time']} |RM{s['ticket_price']:.2f} | Left: {s['available_tickets']}"
                self.show_listbox.insert(tk.END, line)

        def find_show(show_id):
            for s in show_registration_gui.shows:
                if s["show_id"].lower() == show_id.lower():
                    return s
            return None
            
        def search_shows():
            keyword = self.search_entry.get().strip().lower()

            if keyword == "":
                messagebox.showwarning("Warning", "Please enter something to search!")
                return

            self.show_listbox.delete(0, tk.END)
            found = 0
            for s in show_registration_gui.shows:
                if s.get("status", "Active") != "Active":
                    continue
                if (keyword in s["show_id"].lower() or
                    keyword in s["show_title"].lower() or
                    keyword in s["show_date"]):
                    line= f"{s['show_id']} | {s['show_title']} | {s['show_date']} | {s['show_time']} |RM{s['ticket_price']:.2f} | Left: {s['available_tickets']}"
                    self.show_listbox.insert(tk.END, line)
                    found += 1

            if found == 0:
                messagebox.showinfo("Not Found", "No shows found!")
                show_list()

        def view_bookings():
            if len(bookings) == 0:
                messagebox.showinfo("Bookings", "No bookings yet!")
                return

            self.booking_listbox.delete(0, tk.END)
            for b in bookings:
                self.booking_listbox.insert(tk.END, f"{b['booking_id']} | {b['show_id']} | Qty: {b['quantity']}")
                self.booking_listbox.insert(tk.END, f"  {b['cust_Name']}")
                self.booking_listbox.insert(tk.END, f"  RM{b['total_amt']:.2f} | {b['status']}")
                self.booking_listbox.insert(tk.END, "")

            self.booking_box.pack(side= "right", fill= "y", padx= 10, pady= 5, before= title)
            
        def book_tickets():
            show_id = self.show_id_entry.get().strip()
            qty_str = self.qty_entry.get().strip()
            name = self.name_entry.get().strip()

            if len(show_registration_gui.shows)== 0:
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
            show["available_tickets"] -= qty
            show_registration_gui.save_shows()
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
        tk.Button(form, text= "Book Tickets", command= book_tickets,
                  font= ("Arial", 10, "bold"), bg= "#16a34a", fg= "#ffffff",
                  padx= 12, pady= 3).grid(row= 0, column= 6, padx= 10)
        tk.Button(search_form, text= "Search", command= search_shows,
                  font= ("Arial", 10, "bold"), bg= "#2563eb", fg= "#ffffff",
                  padx= 8, pady= 3).grid(row= 0, column= 2, padx= 5)
        tk.Button(search_form, text= "Show All", command= show_list,
                  font= ("Arial", 10, "bold"), bg= "#64748b", fg= "#ffffff",
                  padx= 8, pady= 3).grid(row= 0, column= 3, padx= 5)
        tk.Button(search_form, text= "Refresh Shows", command= show_list,
                  font= ("Arial", 10, "bold"), bg= "#334155", fg= "#ffffff",
                  padx= 8, pady= 3).grid(row= 0, column= 4, padx= 5)
        tk.Button(search_form, text= "View Bookings", command= view_bookings,
                  font= ("Arial", 10, "bold"), bg= "#2563eb", fg= "#ffffff",
                  padx= 8, pady= 3).grid(row= 0, column= 5, padx= 5)
        show_list()

def open_ticket_booking():
    window = tk.Toplevel()
    window.title("Ticket Booking")
    window.geometry("1050x560")
    window.configure(bg= "#111827")
    TicketBookFrame(window).pack(fill= "both", expand= True)
