#radiobutton 

from tkinter import *




window = Tk()
icon = PhotoImage(file='ado_dev.png')
window.iconphoto(True, icon) 

food = ["pizza", "hamburger", "hotdog"]
#pizzaImage = PhotoImage(file='pizza.png')
#hamburgerImage = PhotoImage(file='hamburger.png')
#hotdogImage = PhotoImage(file='hotdog.png')
#foodImages = [pizzaImage,hamburgerImage,hotdogImage]


x = IntVar()
for index in range(len(food)):
    radiobutton = Radiobutton(window,
                                text=food[index], #add food to the radiobutton
                                variable=x, #groups radiobuttons together if they share the same variable
                                value=index, #assigns a different value to each radiobutton
                                padx=25, #add padding on the x-axis
                                pady=10, #add padding on the y-axis
                                font=("impact", 20), #change the font and size of the text
                                #image=foodImages[index], #add image to the radiobutton
                                compound='left',
                                indicatoron=0, #removes the circle indicator from the radiobutton
                                width=10, #change the width of the radiobutton
                                command=lambda: print("You ordered: " + food[x.get()]) #if the radiobutton is clicked, print the food that was ordered
                                )
                       
    radiobutton.pack(side=BOTTOM,anchor='w')
    radiobutton.config(activebackground="#4ECA06")
window.mainloop()