from tkinter import *

window = Tk()
window.geometry("400x300")
window.title("My GUI Application")

icon = PhotoImage(file='ado_dev.png')
window.iconphoto(True, icon)
window.configure(bg='lightblue')

label = Label(window, text="Welcome to My Application", font=("Arial", 16, "bold", "italic"), bg="lightblue", fg="white")
label.pack()
#label.place(x=50, y=0)

window.mainloop()