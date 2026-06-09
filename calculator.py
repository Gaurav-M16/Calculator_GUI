from tkinter import * 

def calculate(option):
    num1 = int(entry1.get())
    num2 = int(entry2.get())

    if option == 1: 
        result = num1 + num2
    elif option == 2:
        result = num1 - num2
    elif option == 3:
        result = num1 * num2
    elif option == 4:
        result = num1 / num2

    label.config(text=f"Result: {result}")

win = Tk()
win.title("Calculator GUI")
win.geometry('500x500+500+100')
win.resizable(False, False)

label1 = Label(win, text='Enter first number: ', font=('Arial', 20))
label1.grid(row=0, column=0)

label2 = Label(win, text='Enter second number: ', font=('Arial', 20))
label2.grid(row=1, column=0)

entry1 = Entry(win)
entry1.grid(row=0, column=1)

entry2 = Entry(win)
entry2.grid(row=1, column=1)

label = Label(win, text='Result: ')
label.grid(row=3, column=0)

button = Button(win, text='Add', command=lambda: calculate(1))
button.grid(row=4, column=0)

button = Button(win, text='Subtract', command=lambda: calculate(2))
button.grid(row=5, column=0)

button = Button(win, text='Multiply', command=lambda: calculate(3))
button.grid(row=6, column=0)

button = Button(win, text='Divide', command=lambda: calculate(4))
button.grid(row=7, column=0)


win.mainloop()