========================================================================
STAGE SHOW TICKET BOOKING ASSISTANT APP
AMCS1034 Software Development Fundamentals - Practical Assignment
========================================================================

ABOUT
------------------------------------------------------------------------
This is a simple Python desktop app with a GUI (built with tkinter).
It helps manage stage show schedules, ticket bookings, cancellations, 
receipts, and sales reports in one place.

GROUP MEMBERS AND MODULES
------------------------------------------------------------------------
Module 1 - Show Registration & Management    : Thiang Zhen Yong
Module 2 - Show Listing & Ticket Booking     : Chow Xin Yi
Module 3 - Booking Cancellation & Refund     : PRASHEILA A/P PADMANATHAN
Module 4 - Payment & Sales Management        : Sit Wei Yi
Group Leader                                 : Thiang Zhen Yong

(Note: Modules 4 and 5 from the brief are combined into Module 4.)

------------------------------------------------------------------------
1. REQUIREMENTS
------------------------------------------------------------------------
- Python 3.10 or higher (3.12 recommended).
- Download: https://www.python.org/downloads/
- On Windows, tick "Add python.exe to PATH" during setup.
- Built-in Python libraries only (NO extra installation needed):
  tkinter, json, os, datetime
- On Linux, if tkinter is missing, run: sudo apt install python3-tk

------------------------------------------------------------------------
2. FOLDER LAYOUT
------------------------------------------------------------------------
Keep all files in the same folder ("Source Code/"). Do not rename them:

Source Code/
  |-- gui.py                      (Main Menu - Run this file)
  |-- show_registration.py        (Module 1)
  |-- show_registration_gui.py    (Module 1)
  |-- ticket_booking_gui.py       (Module 2)
  |-- cancellation_gui.py         (Module 3)
  |-- report_v2_4.py              (Module 4)
  |-- shows.json                  (Auto-saved show data)
  |-- bookings.json               (Auto-saved booking data)
  |-- receipts.json               (Auto-saved receipt data)

------------------------------------------------------------------------
3. HOW TO RUN
------------------------------------------------------------------------
Using IDLE:
1. Open Python IDLE.
2. Click File -> Open... and select "gui.py" in the "Source Code" folder.
3. Press F5 (or click Run -> Run Module).

Using Terminal / VS Code:
1. Open terminal in the "Source Code" folder.
2. Type: python gui.py

------------------------------------------------------------------------
4. IMPORTANT NOTES
------------------------------------------------------------------------
- Always start the app from "gui.py" so all modules share live data.
- Recommended order for testing:
  1) Add a show in Module 1.
  2) Book tickets in Module 2 to get a Booking ID.
  3) Create a receipt in Module 4 (5+ tickets get a 10% discount).
  4) Cancel a booking in Module 3 (returns seats and voids the receipt).
- Soft Delete (Void) moves records to the Recycle Bin so you can restore 
  them. Hard Delete removes records forever.
- All changes are saved automatically to the .json files.

------------------------------------------------------------------------
5. COMMON ISSUES (FAQ)
------------------------------------------------------------------------
Q1: "ModuleNotFoundError" when running gui.py.
A1: Make sure all 5 .py files are in the exact same folder and have no 
    extra suffixes (like _2).

Q2: "No shows available" or "Booking ID not found".
A2: Add a show in Module 1 first, then book a ticket in Module 2 before 
    testing cancellation or payment.

Q3: A record disappeared after clicking Void / Soft Delete.
A3: Click the "Recycle Bin" / "View Voided" button to view or restore it.

Q4: "PermissionError" or files cannot save.
A4: Extract the .zip file completely before running gui.py. Do not run 
    it inside the zip preview window.
========================================================================
