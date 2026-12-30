#listBox

from tkinter import *

def submitButton():
    selected = Lb.curselection() #get the index of the selected item(s)
    for i in selected:
        print(Lb.get(i)) #print the selected item(s)

    #another way to get the selected item(s) is to use the get method with the index of the selected item(s)
    """food = []

    for index in Lb.curselection():
        food.insert(index,Lb.get(index))

    print("You have ordered: ")
    for index in food:
        print(index)"""

def add():
    Lb.insert(Lb.size(), entry.get()) #add the text from the entry widget to the end of the listbox
    Lb.config(height = Lb.size()) #set the height of the listbox to the number of items in it

def delete():
    selected = Lb.curselection() #get the index of the selected item(s)
    for i in reversed(selected): #delete the selected item(s) in reverse order so that the index of the remaining items does not change
        Lb.delete(i)               #delete the selected item(s)
    Lb.config(height = Lb.size()) #set the height of the listbox to the number of items in it

window = Tk()

Lb = Listbox(window,
             bg = "#FFEA74",
             fg = "black",
             font = ("constantic", 20),
             width = 15,
             selectmode = MULTIPLE,  
             )
Lb.pack()

Lb.insert(1, "Python")
Lb.insert(2, "Java")
Lb.insert(3, "C++")
Lb.insert(4, "C#")

Lb.config(height = Lb.size()) #set the height of the listbox to the number of items in it

entry = Entry(window)
entry.pack(side = LEFT, anchor = 'nw')
entry.config(font = ("constantic"))

addButton = Button(window,
                       text = "+",
                        command = add)
addButton.pack( anchor = 'ne')

submitButton = Button(window,
                       text = "Submit",
                        command = submitButton)

submitButton.pack(side = LEFT, anchor = 's')


deleteButton = Button(window,
                       text = "Delete",
                        command = delete)

deleteButton.pack(side = BOTTOM, anchor = 'se')

window.mainloop()