#scale

from tkinter import *

def display():
    print("Temperature is "+ str(scale.get())+ " degrees celsius")

window = Tk()

hotimage = "🔥"
hotlabel = Label(window,text=hotimage)
hotlabel.config(font=("Consolas",30))
hotlabel.pack(side=TOP)

scale = Scale(window, 
              from_=100, to=-100, #defines the range of the scale
                orient=VERTICAL, #defines the orientation of the scale
                length=500, #defines the length of the scale
                tickinterval=10, #defines the interval of the ticks on the scale
                #showvalue=0 #hides the value of the scale
                troughcolor = '#69EAFF',
                #fg = '#FF1C00',
                #bg = '#111111'
                )
scale.pack()
scale.set(((scale['from']-scale['to'])/2)+scale['to']) #set current value of slider

coldimage = "❄️"
coldlabel = Label(window,text=coldimage)
coldlabel.config(font=("Consolas",30))
coldlabel.pack(side=TOP)


button = Button(window,text="Get Temperature", command=display)
button.pack()

window.mainloop()