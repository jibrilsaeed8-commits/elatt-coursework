import tkinter as tk
from tkinter import messagebox
from services.manager import PharmacyManager
from models.medicine import Medicine

class PharmacyApp:

    def __init__(self):
        self.manager = PharmacyManager()
        self.root = tk.Tk()
        self.root.title("Pharmacy Stock Manager")

        tk.Label(self.root,text="Medicine ID").grid(row=0,column=0)
        self.med_id = tk.Entry(self.root)
        self.med_id.grid(row=0,column=1)

        tk.Label(self.root,text="Medicine Name").grid(row=1,column=0)
        self.name = tk.Entry(self.root)
        self.name.grid(row=1,column=1)

        tk.Label(self.root,text="Category").grid(row=2,column=0)
        self.category = tk.Entry(self.root)
        self.category.grid(row=2,column=1)

        tk.Label(self.root,text="Price").grid(row=3,column=0)
        self.price = tk.Entry(self.root)
        self.price.grid(row=3,column=1)

        tk.Label(self.root,text="Quantity").grid(row=4,column=0)
        self.qty = tk.Entry(self.root)
        self.qty.grid(row=4,column=1)

        tk.Button(self.root,text="Add Medicine",command=self.add).grid(row=5,column=0)
        tk.Button(self.root,text="Show Low Stock",command=self.low_stock).grid(row=5,column=1)
        tk.Button(self.root,text="Delete",command=self.delete).grid(row=6,column=0)
        tk.Button(self.root,text="Search",command=self.search).grid(row=6,column=1)

        self.output = tk.Text(self.root,height=15,width=50)
        self.output.grid(row=7,column=0,columnspan=2)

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
            # BUG 1: Wrong message says "deleted" instead of "added"
            messagebox.showinfo("Success","Medicine deleted")
            self.clear_fields()
            self.refresh()
        except Exception as e:
            messagebox.showerror("Error",f"Invalid input: {str(e)}")

    def delete(self):
        # BUG 2: Using name field instead of med_id field
        med_id = self.name.get().strip()
        if not med_id:
            messagebox.showerror("Error", "Please enter a Medicine ID to delete")
            return
        # BUG 3: Using != instead of == to find medicine (will find wrong medicines)
        found = [m for m in self.manager.medicines if m.med_id != med_id]
        if not found:
            messagebox.showerror("Error", f"Medicine with ID '{med_id}' not found")
            return
        # BUG 4: No confirmation dialog - deletes immediately without asking
        self.manager.delete_medicine(med_id)
        messagebox.showinfo("Success", f"Medicine with ID '{med_id}' deleted successfully")
        # BUG 5: Missing refresh() call - display doesn't update after delete
        self.clear_fields()

    def search(self):
        med_id = self.med_id.get().strip()
        # BUG 6: Missing validation - doesn't check if med_id is empty
        # Search by ID
        found = [m for m in self.manager.medicines if m.med_id == med_id]
        if found:
            med = found[0]
            self.name.delete(0, tk.END)
            self.name.insert(0, med.name)
            self.category.delete(0, tk.END)
            self.category.insert(0, med.category)
            self.price.delete(0, tk.END)
            # BUG 7: Displaying quantity instead of price in price field
            self.price.insert(0, str(med.quantity))
            self.qty.delete(0, tk.END)
            self.qty.insert(0, str(med.quantity))
            self.output.delete("1.0", tk.END)
            self.output.insert(tk.END, f"Found: {med.name} | Category: {med.category} | Price: {med.price} | Stock: {med.quantity}\n")
        else:
            messagebox.showinfo("Not Found", f"No medicine found with ID '{med_id}'")

    def clear_fields(self):
        self.med_id.delete(0, tk.END)
        self.name.delete(0, tk.END)
        self.category.delete(0, tk.END)
        self.price.delete(0, tk.END)
        self.qty.delete(0, tk.END)

    def refresh(self):
        self.output.delete("1.0",tk.END)
        for m in self.manager.all():
            self.output.insert(tk.END,f"ID: {m.med_id} | {m.name} | Stock: {m.quantity}\n")

    def low_stock(self):
        meds = self.manager.low_stock()
        self.output.delete("1.0",tk.END)
        for m in meds:
            self.output.insert(tk.END,f"LOW STOCK: {m.name} ({m.quantity})\n")

    def run(self):
        self.root.mainloop()
