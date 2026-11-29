#TicketBooking (Module2)
#completed BUT MIGHT CHANGE if I have more time!!

import show_registration

bookings = []
bookingCount = {"booking": 500}
#above might need a new .py to prevent error (test later)

def showList():
    print("="*5, "SHOWS AVAILABLE", "="*5)
    if len(show_registration.shows) == 0:
        print("!NO CURRENT SHOWS AVAILABLE!")
        return
    for show in show_registration.shows:
        print("-"*8)
        print("Show ID:", show["show_id"])
        print("Show Title:", show["show_title"])
        print("Show Date:", show["show_date"])
        print("Show Time:", show["show_time"])
        print("Ticket Price: RM{:.2f}".format(show["ticket_price"]))
        print("Available Tickets:", show["available_tickets"])
    print ("-"*8)
    

def findShow(show_id):
    for show in show_registration.shows:
        if show["show_id"].lower() == show_id.lower():
            return show
    return None


def bookTickets():
    print("="*5, "TICKET BOOKING", "="*5)
    if len(show_registration.shows)== 0:
        print("!NO CURRENT SHOWS AVAILABLE!")
        return

    showList()
    show_id = input("Please Enter The Show ID You'd Like to Book: ").strip()
    show = findShow(show_id)
    if show is None:
        print("Invalid Show ID... Please try again.")
        return
    
    try:
        qty = int(input("Please Enter The Quantity of Tickets: "))
    except ValueError:
        print("Please Enter a Valid Quantity!")
        return
    if qty <= 0:
        print("Quantity Must At Least be 1!")
        return
    if qty > show["available_tickets"]:
        print("Sorry, we don't have enough tickets, only", show["available_tickets"], "left!")
        return
    
    name = input("Please Enter Your Name: ").strip()
    if name == "":
        print("This Cannot be Empty! Please fill it in")
        return

    bookingCount["booking"] += 1
    booking_id = "B" + str(bookingCount["booking"])
    total = qty*show["ticket_price"]

    bookings.append({ "booking_id": booking_id, "show_id": show["show_id"],
                      "cust_Name": name, "quantity": qty, "total_amt": total,
                      "status": "Confirmed",})

    show["available_tickets"] -=qty

    print(">>>><", "Booking Successful!!", "><<<<")
    print("-"*10)
    print("Booking ID : ", booking_id)
    print("Show Title : ", show["show_title"])
    print("Quantity   : ", qty)
    print("Total      : RM{:.2f}".format(total))
    print("-"*10)

def ticketBookingMenu():
    while True:
        print("="*20)
        print("  TICKET BOOKING")
        print("="*20)
        print("1. View All Shows")
        print("2. Book Tickets")
        print("3. Back to Main Menu")
        print("="*20)

        choice = input("Enter Your Choice: ").strip()
        if choice == "1":
            showList()
        elif choice == "2":
            bookTickets()
        elif choice == "3":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid Choice! Please Try Again...")


#Test DATA// Delete Before Merging!!
show_registration.shows.append({"show_id": "S001", "show_title": "Hamilton",
                                "show_date": "12/12/2026", "show_time": "8:30",
                                "ticket_price": 80, "available_tickets": 50})
#Test DATA^^^-------

if __name__ == "__main__":
    ticketBookingMenu()
