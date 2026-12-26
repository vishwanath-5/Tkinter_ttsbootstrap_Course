from tkinter import *
import ttkbootstrap as tb

root = tb.Window(themename='superhero')

# root = Tk()
root.title("TTK Bootstrap! Meter!")
# root.iconbitmap('images/image.py')
root.geometry('500x650')

def up():
    my_meter.step(10)

def down():
    my_meter.step(-10)

global counter
counter = 30

def clicker():
    global counter
    if counter <=100:
        my_meter.configure(amountused = counter)
        counter+=5
        my_button.configure(text=f"Click Me {my_meter.amount_used_var.get()}")

my_meter = tb.Meter(root, bootstyle='danger',
                    subtext='Tkinter Learned',
                    interactive=True,
                    text_right='%',
                    # text_left='$',
                    meter_type='full', # Can be semi
                    stripe_thickness=10,
                    meter_size=200,
                    padding=50,
                    amount_used=0,
                    amount_total=100,
                    subtext_style='light'
                    )
my_meter.pack(pady=50)

my_button = tb.Button(root, text="Click Me 5", command=clicker)
my_button.pack(pady=20)

my_button2 = tb.Button(root, text="Step Up", command=up)
my_button2.pack(pady=20)

my_button3 = tb.Button(root, text="Step Down", command=down)
my_button3.pack(pady=20)

root.mainloop()