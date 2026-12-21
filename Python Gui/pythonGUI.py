from email.mime import image
from tkinter import *

# widget = an element of the GUI that allows user interaction, such as buttons, labels, text boxes, etc.
# window = the main window of the GUI application, where all the widgets will be placed

def click_fun():
    print("hello bro") 

window = Tk() # instantiate an instance of a window
window.geometry("400x300")
window.title("My GUI Application")

icon = PhotoImage(file='ado_dev.png')
window.iconphoto(True, icon) 
window.configure(bg='lightblue')
photo = PhotoImage(file='ado_dev.png')

# label = an area widget where you can display text or images

label = Label(window, text="Welcome to My Application", 
                font=("Arial", 16, "bold", "italic"), 
                bg="lightblue", fg="white", 
                relief= "raised", bd=5, padx=10, pady=10,
                image=photo, compound="top") # compound allows you to display both text and image in the label
label.pack()
#label.place(x=50, y=0)

# Button
button = Button(window, text="Click Me", command=click_fun)
button.pack()
button.config(font=('Ink Free',50,'bold'))
button.config(bg='#ff6200')  #background
button.config(fg='#fffb1f')  #foreground
button.config(activebackground='#FF0000')
button.config(activeforeground='#fffb1f')
#image = PhotoImage(file='point_emoji.png')
#button.config(image=image)
button.config(compound='bottom')
#button.config(state=DISABLED) #disabled button (ACTIVE/DISABLED)

window.mainloop() # place window on computer screen and listen for events