# ==========================================
# STAGE SHOW TICKET BOOKING SYSTEM
# BOOKING CANCELLATION MODULE (Module 3)
# ==========================================

import ticket_booking


def findBooking(booking_id):
    for booking in ticket_booking.bookings:
        if booking["booking_id"].lower() == booking_id.lower():
            return booking
    return None


def cancelBooking():
    print("=" * 5, "BOOKING CANCELLATION", "=" * 5)

    booking_id = input("Enter Booking ID: ").strip()
    booking = findBooking(booking_id)

    # Invalid booking
    if booking is None:
        print("Invalid Booking ID.")
        return

    # Already cancelled
    if booking["status"] == "Cancelled":
        print("This booking is already cancelled.")
        return

    # Show may have been deleted in Show Registration after booking
    show = ticket_booking.findShow(booking["show_id"])

    # Confirm
    confirm = input("Cancel {} ticket(s)? (y/n): ".format(booking["quantity"])).strip().lower()
    if confirm != "y":
        print("Cancellation aborted.")
        return

    # Update status and restore tickets
    booking["status"] = "Cancelled"
    if show is not None:
        show["available_tickets"] += booking["quantity"]

    print(">>>><", "Booking Cancelled!!", "><<<<")
    print("-" * 10)
    print("Booking ID        :", booking["booking_id"])
    if show is not None:
        print("Show Title        :", show["show_title"])
        print("Tickets Restored  :", booking["quantity"])
        print("Available Tickets :", show["available_tickets"])
    else:
        print("Note: show no longer exists, tickets not restored.")
    print("Refund Amount     : RM{:.2f}".format(booking["total_amt"]))
    print("-" * 10)


def cancellationMenu():
    while True:
        cancelBooking()
        again = input("\nCancel another booking? (y/n): ").strip().lower()
        if again != "y":
            print("Returning to Main Menu...")
            break


# Test DATA// Delete Before Merging!!
if __name__ == "__main__":
    import show_registration
    show_registration.shows.append({"show_id": "S001", "show_title": "Hamilton",
                                    "show_date": "12/12/2026", "show_time": "8:30",
                                    "ticket_price": 80, "available_tickets": 46})
    ticket_booking.bookings.append({"booking_id": "B501", "show_id": "S001",
                                    "cust_Name": "Alice", "quantity": 4,
                                    "total_amt": 320, "status": "Confirmed"})
    cancellationMenu()
# Test DATA^^^-------
