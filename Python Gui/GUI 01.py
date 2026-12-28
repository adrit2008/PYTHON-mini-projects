
from tkinter import *

count = 0

def click():
    global count
    count+=1
    label.config(text=count)
    #label2.pack()

window = Tk()
icon = PhotoImage(file='ado_dev.png')
window.iconphoto(True, icon) 
window.config(bg="#720ff3")

button = Button(window,text='Do not click me')
button.config(command=click) #performs call back of function
button.config(font=('Ink Free',50,'bold'))
button.config(bg="#bbff00")
button.config(fg="#000000")
button.config(activebackground="#129E97")
button.config(activeforeground="#ffffff")
#image = PhotoImage(file='point_emoji.png')
#button.config(image=image)
button.config(compound='bottom')
#button.config(state=DISABLED) #disabled button (ACTIVE/DISABLED)
label = Label(window,text=count) # to display the count of clicks
label.config(font=('Monospace',50), bg="#720ff3")
label.pack()
button.pack()
#label2 = Label(window,image=image)
window.mainloop()