from tkinter import *
from tkinter import messagebox

def click():
    choice = x.get()
    if choice == 1:
        messagebox.showwarning(title="Warning", message="This is a warning!")
    elif choice == 2:
        messagebox.showinfo(title="Information", message="This is an information!")
    elif choice == 3:
        messagebox.showerror(title="Error", message="This is an error!")
    elif choice == 4:
        if messagebox.askokcancel(title="Ask Ok Cancel", message="Do you want to continue?"):
            messagebox.showinfo(title="Information", message="Great! You clicked Ok!")
        else:
            messagebox.showinfo(title="Information", message="You clicked Cancel!")
    elif choice == 5:
        if messagebox.askretrycancel(title="Ask Retry Cancel", message="Do you want to retry?"):
            messagebox.showinfo(title="Information", message="Great! You clicked Retry!")
        else:
            messagebox.showinfo(title="Information", message="You clicked Cancel!")
    elif choice == 6:
        if messagebox.askyesno(title="Ask Yes No", message="Do you want to continue?"):
            messagebox.showinfo(title="Information", message="Great! You clicked Yes!")
        else:
            messagebox.showinfo(title="Information", message="You clicked No!")
    else:
        answer = messagebox.askquestion(title="Ask Question", message="Do you want to continue?")
        if answer == "yes":
            messagebox.showinfo(title="Information", message="Great! You clicked Yes!")
        else:
            messagebox.showinfo(title="Information", message="You clicked No!")

window = Tk()
window.title("Message Boxes")

x = IntVar(value=1)

options = [
    ("1. Warning", 1),
    ("2. Info", 2),
    ("3. Error", 3),
    ("4. Ok / Cancel", 4),
    ("5. Retry / Cancel", 5),
    ("6. Yes / No", 6),
    ("7. Ask Question", 7),
]

for label, val in options:
    radiobutton = Radiobutton(window, text=label, variable=x, value=val, font=("constantic", 15))
    radiobutton.pack(anchor=W)

button = Button(window, text="Show Message Box", command=click)
button.pack(pady=10)

window.mainloop()
