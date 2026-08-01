from __future__ import annotations
import tkinter as tk
from pathlib import Path
from tkinter import ttk, messagebox

from models import Medicine
from storage import PharmacyManager
from utils import validate_medicine_data

class PharmacyApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Mini Pharmacy Stock Management System")
        self.root.geometry("1220x760")
        self.root.minsize(1100, 700)
        self.root.configure(bg="#f5f7fa")

        self.base_dir = Path(__file__).resolve().parent
        self.manager = PharmacyManager(self.base_dir / "data" / "medicines.json")
        self.selected_id: str | None = None

        self._load_images()
        self._configure_style()
        self._build_layout()
        self.refresh_table()

    def _load_images(self) -> None:
        self.banner_image = None
        self.app_icon = None
        banner_path = self.base_dir / "assets" / "banner.png"
        icon_path = self.base_dir / "assets" / "app_icon.png"

        if banner_path.exists():
            self.banner_image = tk.PhotoImage(file=str(banner_path))
        if icon_path.exists():
            self.app_icon = tk.PhotoImage(file=str(icon_path))
            self.root.iconphoto(True, self.app_icon)

    def _configure_style(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#f5f7fa")
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("Header.TLabel", background="#f5f7fa", foreground="#15384a", font=("Segoe UI", 20, "bold"))
        style.configure("SubHeader.TLabel", background="#f5f7fa", foreground="#4a6572", font=("Segoe UI", 10))
        style.configure("Form.TLabel", background="#ffffff", foreground="#1f2d3a", font=("Segoe UI", 10, "bold"))
        style.configure("TButton", font=("Segoe UI", 10), padding=8)
        style.configure("Primary.TButton", font=("Segoe UI", 10, "bold"), padding=9)
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#cfe8ff")], foreground=[("selected", "#102a43")])

    def _build_layout(self) -> None:
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(2, weight=1)
        self._build_top_banner()
        self._build_toolbar()
        self._build_main_content()
        self._build_status_bar()
        self._build_menu()

    def _build_top_banner(self) -> None:
        banner_frame = ttk.Frame(self.root)
        banner_frame.grid(row=0, column=0, sticky="ew", padx=16, pady=(16, 10))
        if self.banner_image:
            ttk.Label(banner_frame, image=self.banner_image, background="#f5f7fa").grid(row=0, column=0, sticky="ew")
        else:
            fallback = tk.Canvas(banner_frame, height=130, bg="#125472", highlightthickness=0)
            fallback.create_text(24, 35, anchor="w", text="Mini Pharmacy Stock Management System",
                                 fill="white", font=("Segoe UI", 22, "bold"))
            fallback.create_text(24, 78, anchor="w",
                                 text="Object-oriented Python application with stock control, search, updates and file storage",
                                 fill="#d8ebf2", font=("Segoe UI", 11))
            fallback.grid(row=0, column=0, sticky="ew")

    def _build_toolbar(self) -> None:
        toolbar = ttk.Frame(self.root)
        toolbar.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 10))
        toolbar.grid_columnconfigure(2, weight=1)
        ttk.Label(toolbar, text="Search medicine:", style="SubHeader.TLabel").grid(row=0, column=0, padx=(2, 8), sticky="w")
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(toolbar, textvariable=self.search_var, width=34)
        search_entry.grid(row=0, column=1, sticky="w")
        search_entry.bind("<KeyRelease>", lambda _event: self.refresh_table())

        ttk.Button(toolbar, text="Show All", command=self._clear_search).grid(row=0, column=2, sticky="w", padx=10)
        ttk.Button(toolbar, text="Low Stock Only", command=self._show_low_stock).grid(row=0, column=3, padx=6)
        ttk.Button(toolbar, text="Refresh", command=self.refresh_table).grid(row=0, column=4, padx=6)

    def _build_main_content(self) -> None:
        content = ttk.Frame(self.root)
        content.grid(row=2, column=0, sticky="nsew", padx=16, pady=(0, 10))
        content.grid_columnconfigure(0, weight=0)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)
        self._build_form_panel(content)
        self._build_table_panel(content)

    def _build_form_panel(self, parent: ttk.Frame) -> None:
        form_card = ttk.Frame(parent, style="Card.TFrame", padding=18)
        form_card.grid(row=0, column=0, sticky="ns", padx=(0, 14))
        form_card.grid_columnconfigure(0, weight=1)
        ttk.Label(form_card, text="Medicine Details", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 4))
        ttk.Label(form_card, text="Add, update, search and manage stock records.", style="SubHeader.TLabel").grid(row=1, column=0, sticky="w", pady=(0, 16))

        self.entries = {}
        fields = [
            ("Medicine ID", "medicine_id"),
            ("Medicine Name", "name"),
            ("Category", "category"),
            ("Price (£)", "price"),
            ("Quantity", "quantity"),
            ("Expiry Date (YYYY-MM-DD)", "expiry_date"),
        ]
        for idx, (label_text, key) in enumerate(fields, start=2):
            ttk.Label(form_card, text=label_text, style="Form.TLabel").grid(row=idx * 2, column=0, sticky="w", pady=(0, 6))
            entry = ttk.Entry(form_card, width=34)
            entry.grid(row=idx * 2 + 1, column=0, sticky="ew", pady=(0, 10))
            self.entries[key] = entry

        button_frame = ttk.Frame(form_card, style="Card.TFrame")
        button_frame.grid(row=20, column=0, sticky="ew", pady=(8, 0))
        button_frame.grid_columnconfigure((0, 1), weight=1)
        ttk.Button(button_frame, text="Add Medicine", style="Primary.TButton", command=self.add_medicine).grid(row=0, column=0, sticky="ew", padx=(0, 6), pady=4)
        ttk.Button(button_frame, text="Update Selected", command=self.update_medicine).grid(row=0, column=1, sticky="ew", padx=(6, 0), pady=4)
        ttk.Button(button_frame, text="Delete Selected", command=self.delete_medicine).grid(row=1, column=0, sticky="ew", padx=(0, 6), pady=4)
        ttk.Button(button_frame, text="Clear Form", command=self.clear_form).grid(row=1, column=1, sticky="ew", padx=(6, 0), pady=4)
        self.low_stock_var = tk.StringVar(value="Low stock items: 0")
        ttk.Label(form_card, textvariable=self.low_stock_var, style="SubHeader.TLabel").grid(row=21, column=0, sticky="w", pady=(16, 0))

    def _build_table_panel(self, parent: ttk.Frame) -> None:
        table_card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        table_card.grid(row=0, column=1, sticky="nsew")
        table_card.grid_columnconfigure(0, weight=1)
        table_card.grid_rowconfigure(1, weight=1)
        ttk.Label(table_card, text="Medicine Inventory", style="Header.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 12))

        columns = ("medicine_id", "name", "category", "price", "quantity", "expiry_date")
        self.tree = ttk.Treeview(table_card, columns=columns, show="headings", selectmode="browse")
        headings = {
            "medicine_id": "Medicine ID",
            "name": "Medicine Name",
            "category": "Category",
            "price": "Price (£)",
            "quantity": "Quantity",
            "expiry_date": "Expiry Date",
        }
        widths = {"medicine_id": 110, "name": 220, "category": 150, "price": 100, "quantity": 90, "expiry_date": 120}
        for column in columns:
            self.tree.heading(column, text=headings[column])
            self.tree.column(column, width=widths[column], anchor="center")
        self.tree.tag_configure("low_stock", background="#fff1f0")
        self.tree.tag_configure("normal", background="#ffffff")
        self.tree.bind("<<TreeviewSelect>>", self._on_tree_select)

        y_scroll = ttk.Scrollbar(table_card, orient="vertical", command=self.tree.yview)
        x_scroll = ttk.Scrollbar(table_card, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
        self.tree.grid(row=1, column=0, sticky="nsew")
        y_scroll.grid(row=1, column=1, sticky="ns")
        x_scroll.grid(row=2, column=0, sticky="ew")

    def _build_status_bar(self) -> None:
        self.status_var = tk.StringVar(value="Ready")
        status = ttk.Label(self.root, textvariable=self.status_var, relief="sunken", anchor="w", padding=8)
        status.grid(row=3, column=0, sticky="ew")

    def _build_menu(self) -> None:
        menu_bar = tk.Menu(self.root)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Refresh Data", command=self.refresh_table)
        file_menu.add_command(label="Clear Form", command=self.clear_form)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About", command=self._show_about)
        menu_bar.add_cascade(label="File", menu=file_menu)
        menu_bar.add_cascade(label="Help", menu=help_menu)
        self.root.config(menu=menu_bar)

    def _collect_form_data(self) -> Medicine | None:
        data = {key: entry.get() for key, entry in self.entries.items()}
        is_valid, message = validate_medicine_data(**data)
        if not is_valid:
            messagebox.showerror("Invalid Data", message)
            self.status_var.set(message)
            return None
        return Medicine(
            medicine_id=data["medicine_id"].strip(),
            name=data["name"].strip(),
            category=data["category"].strip(),
            price=float(data["price"]),
            quantity=int(data["quantity"]),
            expiry_date=data["expiry_date"].strip(),
        )

    def add_medicine(self) -> None:
        medicine = self._collect_form_data()
        if medicine is None:
            return
        try:
            self.manager.add_medicine(medicine)
            self.refresh_table()
            self.clear_form()
            self.status_var.set(f"Medicine '{medicine.name}' added successfully.")
        except ValueError as error:
            messagebox.showerror("Add Medicine", str(error))
            self.status_var.set(str(error))

    def update_medicine(self) -> None:
        if not self.selected_id:
            messagebox.showwarning("Update Medicine", "Please select a medicine to update.")
            return
        updated = self._collect_form_data()
        if updated is None:
            return
        try:
            self.manager.update_medicine(self.selected_id, updated)
            self.refresh_table()
            self.clear_form()
            self.status_var.set(f"Medicine '{updated.name}' updated successfully.")
        except ValueError as error:
            messagebox.showerror("Update Medicine", str(error))
            self.status_var.set(str(error))

    def delete_medicine(self) -> None:
        if not self.selected_id:
            messagebox.showwarning("Delete Medicine", "Please select a medicine to delete.")
            return
        selected_name = self.entries["name"].get().strip() or self.selected_id
        should_delete = messagebox.askyesno("Delete Medicine", f"Are you sure you want to delete '{selected_name}'?")
        if not should_delete:
            return
        try:
            self.manager.delete_medicine(self.selected_id)
            self.refresh_table()
            self.clear_form()
            self.status_var.set("Medicine deleted successfully.")
        except ValueError as error:
            messagebox.showerror("Delete Medicine", str(error))
            self.status_var.set(str(error))

    def refresh_table(self) -> None:
        keyword = self.search_var.get().strip()
        medicines = self.manager.search(keyword)
        self.tree.delete(*self.tree.get_children())
        for medicine in medicines:
            tags = ("low_stock",) if medicine.is_low_stock() else ("normal",)
            self.tree.insert("", "end", values=(
                medicine.medicine_id, medicine.name, medicine.category,
                f"{medicine.price:.2f}", medicine.quantity, medicine.expiry_date
            ), tags=tags)
        low_stock_count = len(self.manager.get_low_stock())
        self.low_stock_var.set(f"Low stock items: {low_stock_count}")
        self.status_var.set(f"{len(medicines)} record(s) displayed.")

    def clear_form(self) -> None:
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.tree.selection_remove(self.tree.selection())
        self.selected_id = None
        self.status_var.set("Form cleared.")

    def _clear_search(self) -> None:
        self.search_var.set("")
        self.refresh_table()

    def _show_low_stock(self) -> None:
        medicines = self.manager.get_low_stock()
        self.tree.delete(*self.tree.get_children())
        for medicine in medicines:
            self.tree.insert("", "end", values=(
                medicine.medicine_id, medicine.name, medicine.category,
                f"{medicine.price:.2f}", medicine.quantity, medicine.expiry_date
            ), tags=("low_stock",))
        self.status_var.set(f"{len(medicines)} low stock record(s) displayed.")

    def _on_tree_select(self, _event=None) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.selected_id = values[0]
        keys = ("medicine_id", "name", "category", "price", "quantity", "expiry_date")
        for key, value in zip(keys, values):
            entry = self.entries[key]
            entry.delete(0, tk.END)
            entry.insert(0, value)
        self.status_var.set(f"Selected medicine: {values[1]}")

    def _show_about(self) -> None:
        messagebox.showinfo(
            "About",
            "Mini Pharmacy Stock Management System\n\n"
            "Built in Python using object-oriented programming and Tkinter.\n"
            "Features include stock control, search, update, delete, validation and JSON file storage."
        )

    def run(self) -> None:
        self.root.mainloop()
