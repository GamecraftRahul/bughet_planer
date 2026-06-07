import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ---------------------- DATABASE CONFIG ----------------------
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'RAHUL123',    # change if needed
    'database': 'budget_management'
}

# ---------------------- DB CONNECTION ----------------------
def get_db():
    return mysql.connector.connect(**DB_CONFIG)

# ====================================================================
#                             MAIN CLASS
# ====================================================================
class BudgetManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Budget Management System - HD Window")
        self.root.geometry("1200x700")              # ★ HD SIZE ADDED
        self.root.configure(bg="#f0f6ff")

        # ---------- Title ----------
        title = tk.Label(root, text="💰 Budget Management System",
                         font=("Segoe UI", 24, "bold"), bg="#1d4ed8",
                         fg="white", pady=12)
        title.pack(fill="x")

        # ---------- Main Frames ----------
        main_frame = tk.Frame(root, bg="#f0f6ff")
        main_frame.pack(fill="both", expand=True, padx=12, pady=12)

        # ★ Left Panel Wider and Height Adjusted
        left = tk.Frame(main_frame, bg="#ffffff", bd=2, relief="ridge")
        left.place(x=10, y=10, width=420, height=650)

        # ★ Right Panel Bigger to Fit Table
        right = tk.Frame(main_frame, bg="#ffffff", bd=2, relief="ridge")
        right.place(x=440, y=10, width=745, height=650)

        # ====================================================================
        #                     LEFT PANEL (INPUT FORM)
        # ====================================================================
        tk.Label(left, text="Expense Details", font=("Segoe UI", 18, "bold"),
                 bg="#ffffff").pack(pady=15)

        f = tk.Frame(left, bg="#ffffff")
        f.pack(pady=10)

        labels = ["Category", "Description", "Amount", "Date (YYYY-MM-DD)"]

        self.category_var = tk.StringVar()
        self.desc_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.date_var = tk.StringVar()

        # ---------- Category ----------
        tk.Label(f, text="Category", font=("Segoe UI", 13),
                 bg="#ffffff").grid(row=0, column=0, sticky="w", pady=10)
        self.category_box = ttk.Combobox(f, textvariable=self.category_var,
                                         font=("Segoe UI", 12), width=22)
        self.category_box['values'] = ("Food", "Travel", "Stationery",
                                       "Recharge", "Daily Use", "Other")
        self.category_box.grid(row=0, column=1, pady=8)

        # ---------- Description ----------
        tk.Label(f, text="Description", font=("Segoe UI", 13),
                 bg="#ffffff").grid(row=1, column=0, sticky="w", pady=10)
        tk.Entry(f, textvariable=self.desc_var, font=("Segoe UI", 12),
                 width=24).grid(row=1, column=1, pady=8)

        # ---------- Amount ----------
        tk.Label(f, text="Amount", font=("Segoe UI", 13),
                 bg="#ffffff").grid(row=2, column=0, sticky="w", pady=10)
        tk.Entry(f, textvariable=self.amount_var, font=("Segoe UI", 12),
                 width=24).grid(row=2, column=1, pady=8)

        # ---------- Date ----------
        tk.Label(f, text="Date (YYYY-MM-DD)", font=("Segoe UI", 13),
                 bg="#ffffff").grid(row=3, column=0, sticky="w", pady=10)
        tk.Entry(f, textvariable=self.date_var, font=("Segoe UI", 12),
                 width=24).grid(row=3, column=1, pady=8)

        # ====================================================================
        #                      BUTTON PANEL (BIGGER & CLEAN)
        # ====================================================================
        btn_frame = tk.Frame(left, bg="#ffffff")
        btn_frame.pack(pady=25)

        tk.Button(btn_frame, text="ADD EXPENSE", width=18, bg="#16a34a",
                  fg="white", font=("Segoe UI", 12, "bold"),
                  command=self.add_expense).grid(row=0, column=0, padx=6, pady=6)

        tk.Button(btn_frame, text="UPDATE", width=18, bg="#ea580c",
                  fg="white", font=("Segoe UI", 12, "bold"),
                  command=self.update_expense).grid(row=1, column=0, padx=6, pady=6)

        tk.Button(btn_frame, text="DELETE", width=18, bg="#dc2626",
                  fg="white", font=("Segoe UI", 12, "bold"),
                  command=self.delete_expense).grid(row=2, column=0, padx=6, pady=6)

        # ====================================================================
        #                     RIGHT PANEL (TABLE + MONTH FILTER)
        # ====================================================================

        # ---------- Month Filter ----------
        filter_frame = tk.Frame(right, bg="#ffffff")
        filter_frame.pack(pady=15)

        tk.Label(filter_frame, text="Select Month:", font=("Segoe UI", 13),
                 bg="#ffffff").grid(row=0, column=0, padx=8)

        self.month_var = tk.StringVar()
        self.month_box = ttk.Combobox(filter_frame, textvariable=self.month_var,
                                      width=20, font=("Segoe UI", 12))
        self.month_box['values'] = ("2025-01", "2025-02", "2025-03", "2025-04", "2025-05")
        self.month_box.grid(row=0, column=1, padx=10)

        tk.Button(filter_frame, text="Show Monthly Report",
                  font=("Segoe UI", 12, "bold"), bg="#2563eb", fg="white",
                  command=self.show_month_expenses).grid(row=0, column=2, padx=10)

        # ---------- Total Label ----------
        self.total_label = tk.Label(right, text="Total: ₹0",
                                    font=("Segoe UI", 16, "bold"),
                                    bg="#ffffff", fg="#1d4ed8")
        self.total_label.pack(pady=5)

        # ---------- Table ----------
        table_frame = tk.Frame(right, bg="#ffffff")
        table_frame.pack(pady=10, fill="both", expand=True)

        columns = ("ID", "Category", "Description", "Amount", "Date")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)

        widths = [80, 140, 280, 120, 120]  # ★ WIDER TABLE COLUMNS
        for col, w in zip(columns, widths):
            self.table.heading(col, text=col)
            self.table.column(col, width=w, anchor="center")

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.load_selected_row)

        self.load_all_expenses()

    # ====================================================================
    #                           FUNCTIONS
    # ====================================================================

    def load_selected_row(self, event):
        selected = self.table.focus()
        if not selected:
            return

        row = self.table.item(selected)['values']

        self.selected_expense_id = row[0]

        self.category_var.set(row[1])
        self.desc_var.set(row[2])
        self.amount_var.set(str(row[3]))
        self.date_var.set(str(row[4]))

    def load_all_expenses(self):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT expense_id, category, description, amount, date FROM expenses")
        rows = cur.fetchall()
        conn.close()

        self.table.delete(*self.table.get_children())
        for r in rows:
            self.table.insert("", tk.END, values=r)

    def add_expense(self):
        category = self.category_var.get()
        desc = self.desc_var.get()
        amt = self.amount_var.get()
        date = self.date_var.get()

        if not (category and desc and amt and date):
            messagebox.showerror("Error", "All fields are required!")
            return

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO expenses (user_id, category, description, amount, date)
            VALUES (1, %s, %s, %s, %s)
        """, (category, desc, amt, date))
        conn.commit()
        conn.close()

        self.load_all_expenses()
        messagebox.showinfo("Success", "Expense Added!")

    def update_expense(self):
        if not hasattr(self, "selected_expense_id"):
            messagebox.showerror("Error", "Select an expense to update!")
            return

        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            UPDATE expenses SET category=%s, description=%s, amount=%s, date=%s
            WHERE expense_id=%s
        """, (
            self.category_var.get(),
            self.desc_var.get(),
            self.amount_var.get(),
            self.date_var.get(),
            self.selected_expense_id
        ))
        conn.commit()
        conn.close()

        self.load_all_expenses()
        messagebox.showinfo("Updated", "Expense Updated!")

    def delete_expense(self):
        if not hasattr(self, "selected_expense_id"):
            messagebox.showerror("Error", "Select an expense to delete!")
            return

        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM expenses WHERE expense_id=%s",
                    (self.selected_expense_id,))
        conn.commit()
        conn.close()

        self.load_all_expenses()
        messagebox.showinfo("Deleted", "Expense Deleted!")

    def show_month_expenses(self):
        month = self.month_var.get()

        if not month:
            messagebox.showerror("Error", "Select a month!")
            return

        conn = get_db()
        cur = conn.cursor()

        cur.execute("""
            SELECT expense_id, category, description, amount, date
            FROM expenses
            WHERE DATE_FORMAT(date, '%Y-%m') = %s
        """, (month,))
        rows = cur.fetchall()

        cur.execute("""
            SELECT SUM(amount) FROM expenses
            WHERE DATE_FORMAT(date, '%Y-%m') = %s
        """, (month,))
        total = cur.fetchone()[0]
        conn.close()

        self.table.delete(*self.table.get_children())
        for r in rows:
            self.table.insert("", tk.END, values=r)

        self.total_label.config(text=f"Total: ₹{total if total else 0}")


# ====================================================================
#                           MAIN LOOP
# ====================================================================
root = tk.Tk()
app = BudgetManager(root)
root.mainloop()
