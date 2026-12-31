"""messagebox is a module in tkinter that provides a set of functions to create various
 types of message boxes. These message boxes can be used to display information, warnings, errors, or ask for user confirmation."""

from tkinter import *
from tkinter import messagebox

def click():
    
    messagebox.showwarning(title = "Warning", message = "This is a warning!")
    messagebox.showinfo(title = "Information", message = "This is an information!")
    messagebox.showerror(title = "Error", message = "This is an error!")


    """if messagebox.askokcancel(title = "Ask Ok Cancel", message = "Do you want to continue?"):
        #print("You clicked Ok!")
        messagebox.showinfo(title = "Information", message = "Great! You clicked Ok!")
    else:
        #print("You clicked Cancel!")
        messagebox.showinfo(title = "Information", message = "You fucked up! You clicked Cancel!")


    if messagebox.askretrycancel(title = "Ask Retry Cancel", message = "Do you want to retry ?"):
            #print("You clicked Ok!")
            messagebox.showinfo(title = "Information", message = "Great! You clicked Ok!")
    else:
            #print("You clicked Cancel!")
            messagebox.showinfo(title = "Information", message = "You fucked up! You clicked Cancel!")


    if messagebox.askyesno(title = "Ask Yes No", message = "Do you want to continue?"):
            #print("You clicked Ok!")
            messagebox.showinfo(title = "Information", message = "Great! You clicked Yes!")
    else:
            #print("You clicked Cancel!")
            messagebox.showinfo(title = "Information", message = "You fucked up! You clicked No!")"""


    #print(messagebox.askquestion(title = "Ask Question", message = "Do you want to continue?"))
    """answer = messagebox.askquestion(title = "Ask Question", message = "Do you want to continue?")
    if answer == "yes":
        messagebox.showinfo(title = "Information", message = "Great! You clicked Yes!")
    else:
        messagebox.showinfo(title = "Information", message = "You fucked up! You clicked No!")"""


    #print(messagebox.askyesnocancel(title = "Ask Yes No Cancel", message = "Do you want to continue?"))
    """answer = messagebox.askyesnocancel(title = "Ask Yes No Cancel", message = "Do you want to continue?")
    if answer == True:
        messagebox.showinfo(title = "Information", message = "Great! You clicked Yes!")
    elif answer == False:
        messagebox.showinfo(title = "Information", message = "You fucked up! You clicked No!")
    else:
        messagebox.showinfo(title = "Information", message = "You clicked Cancel!")"""

    #if you add "icon = 'warning'" to the messagebox, it will show a warning icon. You can also use "icon = 'info'" or "icon = 'error'"
    
window = Tk()

icon = PhotoImage(file='ado_dev.png')
window.iconphoto(True, icon) 

button1 = Button(window, command = click, text = "Show Message Boxes")
button1.pack()


window.mainloop()