from tkinter import *
import ttkbootstrap as tb
from ttkbootstrap import ScrolledText

root = tb.Window(themename='superhero')

# root = Tk()
root.title("TTK Bootstrap! Scrolled Test Widger?!")
# root.iconbitmap('images/image.ico')
# root.iconbitmap(default='images/image.ico')
root.geometry('700x350')

# Text Widget
my_text = ScrolledText(root, height=20, width=110, wrap=WORD, auto_hide=False, bootstyle='danger', hbar=True)
my_text.pack(pady=20)

root.mainloop()