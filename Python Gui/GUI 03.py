#checkbox

from tkinter import *
def display():
    if (x.get() == 1) & (y.get() == 0):
        print("I like Python")
    elif (x.get() == 0) & (y.get() == 1):
        print("I like JAVA")
    elif (x.get() == 1) & (y.get() == 1):
        print("I like both Python and JAVA")
    else:
        print("I don't like programing")    

window = Tk()
window.title("checkbox")
icon = PhotoImage(file='ado_dev.png')
window.iconphoto(True, icon)

x = IntVar()
y = IntVar()

checkbox = Checkbutton(window,text="python", variable=x, onvalue=1, offvalue=0, command=display)
checkbox.pack(side=BOTTOM,anchor="w")
checkbox.config(font=("Consolas",20))
checkbox.config(bg="#111111")
checkbox.config(fg="#00FF00")
checkbox.config(activebackground="#111111")
checkbox.config(activeforeground="#00FF00")
#logo = PhotoImage(file="python.png")
#checkbox.config(image=logo,compound=LEFT)
checkbox.config(padx= 25, pady=10)


checkbox2 = Checkbutton(window,text="JAVA", variable=y, onvalue=1, offvalue=0, command=display)
checkbox2.pack(side=BOTTOM,anchor="w")
checkbox2.config(font=("Consolas",20))
checkbox2.config(bg="#111111")
checkbox2.config(fg="#00FF00")
checkbox2.config(activebackground="#111111")
checkbox2.config(activeforeground="#00FF00")
#logo = PhotoImage(file="python.png")
#checkbox2.config(image=logo,compound=LEFT)
checkbox2.config(padx= 25, pady=10)

window.mainloop()