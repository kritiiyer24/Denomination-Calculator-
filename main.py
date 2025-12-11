import tkinter as tk
from tkinter import messagebox


def calculate():
    try:
        amount=int(entry_amount.get())
        notes=[100,50,20,10,5,1]
        result_text.delete('1.0',tk.END)
        for note in notes:
            count=amount//note
            if count>0:
                result_text.insert(tk.END,f"{note} x {count}\n")
            amount%=note
    except ValueError:
        messagebox.showerror("Invalid","Please enter a valid number")


window=tk.Tk()
window.title("Denomination Calculator: ")
window.geometry("300x400")
tk.Label(window,text="Enter Amount",font=('Arial',12)).pack(pady=5)
entry_amount=tk.Entry(window,font=('Arial',18),justify="center")
entry_amount.pack(pady=5)
tk.Button(window,text="Calculate",command=calculate).pack(pady=10)
tk.Label(window,text="Breakdown.......",font=('Arial',12)).pack(pady=5)
result_text=tk.Text(window,height=15,width=25,font=('Arial',12))
result_text.pack(pady=5)
window.mainloop()

