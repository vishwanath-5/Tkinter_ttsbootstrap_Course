from tkinter import *
import ttkbootstrap as tb
from datetime import date
from ttkbootstrap.dialogs import Querybox

root = tb.Window(themename='superhero')

def datey():
    # Grab the Date
    my_label.config(text=f"You Picked: {my_date.entry.get()}")

def thing():
    cal = Querybox()
    my_label.config(text=f"You Picked: {cal.get_date()}")

# root = Tk()
root.title("TTK Bootstrap! DateEntry")
# root.iconbitmap('images/image.ico')
root.geometry('500x350')

my_date = tb.DateEntry(root, bootstyle='danger', first_weekday=0, start_date=date(2023, 2, 14))
my_date.pack(pady=50)

my_button = tb.Button(root, text='Get Date', bootstyle='danger outline', command=datey)
my_button.pack(pady=20)

my_button = tb.Button(root, text='Get Calendar', bootstyle='success outline', command=thing)
my_button.pack(pady=20)

my_label = tb.Label(root, text='You Picked: ')
my_label.pack(pady=20)

root.mainloop()