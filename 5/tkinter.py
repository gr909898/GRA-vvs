import tkinter as tk
root = tk.Tk()
root.title("calc")


def calc(triangle = 0):
    try:
        a = float(entry_1.get())
        b = float(entry_2.get())
        if a<=0 or b<=0:
            res.config(text = "numbers have to be bigger than zero")
            return 0
        result = 0.5*a*b if triangle else a*b
        res.config(text = "Result - " + str(result))

    except ValueError:
        res.config(text = "input is not numbers")


tk.Label(root, text = "length 1:").pack()
entry_1 = tk.Entry(root)
entry_1.pack()

tk.Label(root, text = "length 2:").pack()
entry_2 = tk.Entry(root)
entry_2.pack()

tk.Button(root, text = "Area of the rectangle", command = lambda: calc(False)).pack(pady=5)
tk.Button(root, text = "Area of the triangle", command = lambda: calc(True)).pack(pady=5)

res = tk.Label(root, text = "Result - ")
res.pack(pady = 10)

root.mainloop()
