from tkinter import *
screen = Tk()
screen.geometry("600x600")
screen.config(background= "white", relief = GROOVE, borderwidth = 10)
Label(screen, text = "website", fg = "black", bg = "white").place(x = 300, y = 70)
Label(screen, text = "enter your username:", fg = "black", bg = "white").place(x = 80, y = 100)
Label(screen, text = "enter your password:", fg = "black", bg = "white").place(x = 80, y = 200)
Entry(screen, bg = "white", fg = "black", width = 25, font = ("Arial 15 ")).place(x = 200, y = 100)
Entry(screen, bg = "white", fg = "black", width = 25, font = ("Arial 15 ")).place(x = 200, y = 200)
Button(screen, text = "submit", bg = "red", fg = "black", width = 10, height = 3, borderwidth = 3, relief = "sunken").place(x = 300, y = 500)

menubar = Menu(screen, background = "green", relief = "raised")
file = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = "File", menu = file)
file.add_command(label = "New File...", command = None)
file.add_command(label = "Save File", command = None)
file.add_command(label = "Open File...", command = None)
file.add_separator()
file.add_command(label = "Exit", command = screen.destroy)

menubar2 = Menu(screen, background = "green", relief = "raised")
edit = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = "Edit", menu = edit)
edit.add_command(label = "Undo", command = None)
edit.add_command(label = "Redo", command = None)
edit.add_separator()
edit.add_command(label = "Cut", command = None)
edit.add_command(label = "Copy", command = None)
edit.add_command(label = "Paste", command = None)
edit.add_separator()
edit.add_command(label = "Exit", command = screen.destroy)

screen.config(menu = menubar)

Label(screen, text = "enter your birthdate (dd/mm/yy)", fg = "black", bg = "white").place(x = 250, y = 300)
Spinbox(screen, from_= 1, to= 31).place(x = 150, y = 350)
Spinbox(screen, from_= 1, to= 12).place(x = 300, y = 350)
Spinbox(screen, from_= 0, to= 25).place(x = 450, y = 350)



screen.mainloop()