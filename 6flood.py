from tkinter import *
import ttkbootstrap as tb

root = tb.Window(themename='superhero')

# root = Tk()
root.title("TTK Bootstrap! Floodguage")
# root.iconbitmap('images/image.py')
root.geometry('500x550')

def starter():
    my_guage.start()

def stopper():
    my_guage.stop()

def incrementer():
    my_guage.step(10)
    my_label.config(text=f'Position: {my_guage.variable.get()}')

my_guage = tb.Floodgauge(root, bootstyle='success', 
                         font=('Helvetica', 18),
                         mask="Pos: {}%",
                         maximum=80,
                         orient='horizontal',
                         value=0,
                         mode='determinate'
                         )
my_guage.pack(pady=50, fill=X, padx=20)

start_button = tb.Button(root, text='Start', bootstyle='danger outline', command=starter)
start_button.pack(pady=20)

stop_button = tb.Button(root, text='Stop', bootstyle='danger outline', command=stopper)
stop_button.pack(pady=20)

inc_button = tb.Button(root, text='Increment', bootstyle='danger outline', command=incrementer)
inc_button.pack(pady=20)

my_label = tb.Label(root, text='Position: ')
my_label.pack(pady=20)

root.mainloop()