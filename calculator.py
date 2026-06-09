from tkinter import *
from tkinter import messagebox


def calculate(option):
    try:
        # Get values from entry boxes
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        # Perform calculation based on button clicked
        if option == 1:
            result = num1 + num2

        elif option == 2:
            result = num1 - num2

        elif option == 3:
            result = num1 * num2

        elif option == 4:
            if num2 == 0:
                raise ZeroDivisionError

            result = num1 / num2

        # Display result
        label_result.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers."
        )

    except ZeroDivisionError:
        messagebox.showerror(
            "Math Error",
            "Cannot divide by zero."
        )

    except Exception as e:
        messagebox.showerror(
            "Unexpected Error",
            f"Something went wrong:\n{e}"
        )


# Create main window
win = Tk()
win.title("Calculator GUI")
win.geometry("500x300+500+100")
win.resizable(False, False)


# First number label and entry
label1 = Label(win, text="Enter first number:", font=("Arial", 14))
label1.grid(row=0, column=0, padx=10, pady=10)

entry1 = Entry(win, font=("Arial", 14))
entry1.grid(row=0, column=1, padx=10, pady=10)


# Second number label and entry
label2 = Label(win, text="Enter second number:", font=("Arial", 14))
label2.grid(row=1, column=0, padx=10, pady=10)

entry2 = Entry(win, font=("Arial", 14))
entry2.grid(row=1, column=1, padx=10, pady=10)


# Result label
label_result = Label(
    win,
    text="Result:",
    font=("Arial", 14)
)
label_result.grid(row=2, column=0, columnspan=2, pady=20)


# Buttons
Button(
    win,
    text="Add",
    width=15,
    command=lambda: calculate(1)
).grid(row=3, column=0, padx=10, pady=5)

Button(
    win,
    text="Subtract",
    width=15,
    command=lambda: calculate(2)
).grid(row=3, column=1, padx=10, pady=5)

Button(
    win,
    text="Multiply",
    width=15,
    command=lambda: calculate(3)
).grid(row=4, column=0, padx=10, pady=5)

Button(
    win,
    text="Divide",
    width=15,
    command=lambda: calculate(4)
).grid(row=4, column=1, padx=10, pady=5)


# Run application
win.mainloop()