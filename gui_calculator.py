import tkinter as tk


def calculate():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        op = operation.get()

        if op == 1:
            result = a + b
        elif op == 2:
            result = a - b
        elif op == 3:
            result = a * b
        elif op == 4:
            result = a / b
        else:
            result = "Select operation"

        result_label.config(text="Result: " + str(result))

    except Exception:
        result_label.config(text="Invalid input")


root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x350")


tk.Label(root, text="Enter First Number").pack()
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter Second Number").pack()
entry2 = tk.Entry(root)
entry2.pack()


tk.Label(root, text="Select Operation").pack()
operation = tk.IntVar()

tk.Radiobutton(root, text="Addition (+)", variable=operation, value=1).pack()
tk.Radiobutton(root, text="Subtraction (-)", variable=operation, value=2).pack()
tk.Radiobutton(root, text="Multiplication (*)", variable=operation, value=3).pack()
tk.Radiobutton(root, text="Division (/)", variable=operation, value=4).pack()


tk.Button(root, text="Calculate", command=calculate).pack(pady=10)


result_label = tk.Label(root, text="Result: ")
result_label.pack()

root.mainloop()
