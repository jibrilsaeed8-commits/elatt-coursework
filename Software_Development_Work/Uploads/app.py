
import tkinter as tk
from tkinter import messagebox
from services.manager import PharmacyManager
from models.medicine import Medicine

class PharmacyApp:

    def __init__(self):
        self.manager = PharmacyManager()
        self.root = tk.Tk()
        self.root.title("Pharmacy Stock Manager")

        tk.Label(self.root,text="Medicine Name").grid(row=0,column=0)
        self.name = tk.Entry(self.root)
        self.name.grid(row=0,column=1)

        tk.Label(self.root,text="Category").grid(row=1,column=0)
        self.category = tk.Entry(self.root)
        self.category.grid(row=1,column=1)

        tk.Label(self.root,text="Price").grid(row=2,column=0)
        self.price = tk.Entry(self.root)
        self.price.grid(row=2,column=1)

        tk.Label(self.root,text="Quantity").grid(row=3,column=0)
        self.qty = tk.Entry(self.root)
        self.qty.grid(row=3,column=1)

        tk.Button(self.root,text="Add Medicine",command=self.add).grid(row=4,column=0)
        tk.Button(self.root,text="Show Low Stock",command=self.low_stock).grid(row=4,column=1)

        self.output = tk.Text(self.root,height=15,width=50)
        self.output.grid(row=5,column=0,columnspan=2)

        self.refresh()

    def add(self):
        try:
            med = Medicine(
                str(len(self.manager.medicines)+1),
                self.name.get(),
                self.category.get(),
                float(self.price.get()),
                int(self.qty.get()),
                "N/A"
            )
            self.manager.add_medicine(med)
            messagebox.showinfo("Success","Medicine added")
            self.refresh()
        except Exception as e:
            messagebox.showerror("Error",f"Invalid input: {str(e)}")

    def refresh(self):
        self.output.delete("1.0",tk.END)
        for m in self.manager.all():
            self.output.insert(tk.END,f"{m.name} | Stock: {m.quantity}\n")

    def low_stock(self):
        meds = self.manager.low_stock()
        self.output.delete("1.0",tk.END)
        for m in meds:
            self.output.insert(tk.END,f"LOW STOCK: {m.name} ({m.quantity})\n")

    def run(self):
        self.root.mainloop()
