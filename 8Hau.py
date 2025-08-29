import tkinter as tk

cua_so = tk.Tk()
cua_so.title("Bàn cờ 8 quân hậu")

khung = tk.Frame(cua_so, padx=10, pady=10, bg="lightgray")
khung.pack()

ban_co = [
    ["", "H", "", "", "", "", "", ""],
    ["", "", "H", "", "", "", "", ""],
    ["", "", "", "H", "", "", "", ""],
    ["", "", "H", "", "", "", "", ""],
    ["", "", "", "", "", "H", "", ""],
    ["", "", "", "", "", "", "H", ""],
    ["", "", "", "", "H", "", "", ""],
    ["", "", "H", "", "", "", "", ""]
]

tk.Label(khung, text="Bàn gốc", font=("Arial", 14, "bold"), bg="lightgray").grid(row=0, column=0, columnspan=8, pady=5)
tk.Label(khung, text="Bàn xử lý", font=("Arial", 14, "bold"), bg="lightgray").grid(row=0, column=9, columnspan=8, pady=5)

for i in range(8):
    for j in range(8):
        bg = "white" if (i + j) % 2 == 0 else "green"
        tk.Label(
            khung, text=ban_co[i][j], font=("Arial", 20, "bold"),
            width=4, height=2, borderwidth=1, relief="solid",
            bg=bg, fg="red"
        ).grid(row=i+1, column=j)

for i in range(8):
    for j in range(8):
        bg = "lightgrey" if (i + j) % 2 == 0 else "black"
        tk.Label(
            khung, text=ban_co[i][j], font=("Arial", 20, "bold"),
            width=4, height=2, borderwidth=1, relief="solid",
            bg=bg, fg="red"
        ).grid(row=i+1, column=j+9)

cua_so.mainloop()
