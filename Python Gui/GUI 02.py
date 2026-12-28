#entry widget = textbox that accepts a single line of user input

from tkinter import *

def submit():
    username = entry.get() #gets entry text
    print("Hello "+username)

def delete():
    entry.delete(0,END) #deletes the line of text

def backspace():
    entry.delete(len(entry.get())-1,END) #delete last character

window = Tk()
logo = PhotoImage(file='ado_dev.png')
window.iconphoto(True, logo)
window.title("user input")
label = Label(window,text="Username: ")
label.config(font=("Consolas",20))
label.pack(side=LEFT)


submit = Button(window,text="submit",command=submit)
submit.pack(side = RIGHT)

delete = Button(window,text="delete",command=delete)
delete.pack(side = RIGHT)

backspace = Button(window,text="backspace",command=backspace)
backspace.pack(side = RIGHT)

entry = Entry()
entry.config(font=('Ink Free',20)) #change font
entry.config(bg='#111111') #background
entry.config(fg='#00FF00') #foreground
entry.config(width=10) #width displayed in characters
#entry.insert(0,'Spongebob') #set default text
#entry.config(state=DISABLED) #ACTIVE/DISABLED
#entry.config(show='*') #replace characters shown with x character
entry.pack()
entry.config(padx= 25, pady=10)


label2 = Label(window,text="Password: ")
label2.config(font=("Consolas",20))
label2.pack(side=LEFT)

entry2 = Entry()
entry2.config(font=('Ink Free',20)) #change font
entry2.config(bg='#111111') #background
entry2.config(fg='#00FF00') #foreground
entry2.config(width=10) #width displayed in characters
#entry.insert(0,'Spongebob') #set default text
#entry.config(state=DISABLED) #ACTIVE/DISABLED
entry2.config(show='*') #replace characters shown with x character
entry2.pack()

window.mainloop()
