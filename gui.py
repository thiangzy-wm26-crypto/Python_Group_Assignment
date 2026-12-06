import tkinter as tk
import show_registration_gui
import report_v2_4
# 做好 GUI 后，把 # 删掉，并把文件名改成你们自己的文件名（不加 .py）：
# import ticket_booking_gui
# GUI முடித்த பிறகு, கீழே உள்ள '#' குறியீட்டை நீக்கிவிட்டு, உங்கள் சொந்த கோப்பு பெயரை ('.py' இல்லாமல்) மாற்றவும்:
# import cancellation_gui

def open_show_page():
    show_registration_gui.open_show_registration()


# 2. Chow Xin Yi (Show Listing & Ticket Booking)
def open_booking_page():
    # 把 pass 删掉！！！，换成你们自己的：文件名.函数名() （例如: ticket_booking_gui.open_booking()）
    pass

# 3. Sheila (Booking Cancellation & Refund)
def open_cancel_page():
    # கீழே உள்ள வரியை உங்கள் சொந்த கோப்பு பெயர் மற்றும் function பெயருக்கு மாற்றவும் (உதாரணம்: cancellation_gui.open_cancel())
    # குறிப்பு: உங்கள் GUI-ஐ இணைத்த பிறகு, கீழே உள்ள 'pass' ！！！ என்பதை நீக்கிவிட்டு உங்கள் function-ஐ எழுதவும்.
    pass

def open_report_page():
    report_v2_4.reportMenu(window)


window = tk.Tk()
window.title("Stage Show Ticket Booking Assistant App")
window.geometry("800x500")

title = tk.Label(
    window,
    text="Stage Show Ticket Booking Assistant App",
    font=("Arial", 20, "bold")
)
title.pack(pady=30)

# Zhen Yong - Show Registration & Management
tk.Button(window, text="Show Registration", width=25,
          command=open_show_page).pack(pady=10)

# Chow Xin Yi - Show Listing & Ticket Booking
# (写好后在括号里加上 , command=open_booking_page )
# 我们先测已完成的部分，未完成的加进去会报错。不是我偷懒不帮你们加
tk.Button(window, text="Ticket Booking", width=25).pack(pady=10)

# Sheila - Booking Cancellation & Refund
# (முடித்த பிறகு, அடைப்புக்குறிக்குள் , command=open_cancel_page என்று சேர்க்கவும்)
#நாம முதல்ல முடிஞ்ச part-அ test பண்ணுவோம், முடிக்காததை சேர்த்தா error வரும். நான் சோம்பேறித்தனத்துல விடல, நீங்க GUI முடிச்சுட்டு function name-அ அங்க போட்டா போதும்!
tk.Button(window, text="Booking Cancellation", width=25).pack(pady=10)

# Sit Wei Yi - Payment & Sales Report
tk.Button(window, text="Payment & Sales Report", width=25,
          command=open_report_page).pack(pady=10)

window.mainloop()
