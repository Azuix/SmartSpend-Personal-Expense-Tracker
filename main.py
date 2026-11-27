
from database import connect_database
from tkinter import ttk, messagebox
import customtkinter as ctk


# ==========================================
# 1. APPLICATION SETTINGS
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("SmartSpend - Personal Expense Tracker")
app.state("zoomed")
app.configure(fg_color="#111827")

# MAIN SCROLLABLE AREA

main_frame = ctk.CTkScrollableFrame(
    app,
    fg_color="#111827",
    scrollbar_button_color="#16A34A",
    scrollbar_button_hover_color="#15803D"
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=5,
    pady=5
)


# ==========================================
# 2. HEADING
# ==========================================

header_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

header_frame.pack(
    fill="x",
    padx=25,
    pady=(20, 5)
)

title = ctk.CTkLabel(
    header_frame,
    text="💰 SmartSpend",
    font=("Arial", 36, "bold"),
    text_color="#34D399"
)

title.pack(anchor="w")

subtitle = ctk.CTkLabel(
    header_frame,
    text="YOUR PERSONAL FINANCE DASHBOARD",
    font=("Arial", 12, "bold"),
    text_color="#9CA3AF"
)

subtitle.pack(anchor="w", padx=5, pady=(3, 0))


# ==========================================
# 3. DASHBOARD CARDS
# ==========================================

dashboard = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

dashboard.pack(
    fill="x",
    padx=25,
    pady=10
)


def create_card(name, color):

    card = ctk.CTkFrame(
        dashboard,
        fg_color="#1E293B",
        corner_radius=20,
        border_width=1,
        border_color="#334155",
        height=125
    )

    card.pack(
        side="left",
        expand=True,
        fill="both",
        padx=10,
        pady=10
    )

    card.pack_propagate(False)

    label = ctk.CTkLabel(
        card,
        text=name,
        font=("Arial", 13, "bold"),
        text_color="#94A3B8"
    )

    label.pack(
        anchor="w",
        padx=20,
        pady=(20, 5)
    )

    value = ctk.CTkLabel(
        card,
        text="₹0.00",
        font=("Arial", 28, "bold"),
        text_color=color
    )

    value.pack(
        anchor="w",
        padx=20,
        pady=(5, 15)
    )

    return value


income_value = create_card("TOTAL INCOME  ↗", "#34D399")
expense_value = create_card("TOTAL EXPENSES  ↘", "#FB7185")
balance_value = create_card("AVAILABLE BALANCE", "#60A5FA")


# ==========================================
# 4. TRANSACTION FORM
# ==========================================

form = ctk.CTkFrame(
    main_frame,
    fg_color="#1F2937",
    corner_radius=15
)

form.pack(
    padx=30,
    pady=15,
    fill="x"
)

heading = ctk.CTkLabel(
    form,
    text="＋  Add New Transaction",
    font=("Arial", 24, "bold"),
    text_color="#F8FAFC"
)

heading.pack(pady=12)


# TRANSACTION TYPE

type_box = ctk.CTkComboBox(
    form,
    values=["Income", "Expense"],
    width=350,
    height=42,
    corner_radius=10,
    border_color="#334155",
    button_color="#10B981",
    button_hover_color="#059669"
)

type_box.pack(pady=8)
type_box.set("Expense")


# CATEGORY

category_box = ctk.CTkComboBox(
    form,
    values=[
        "Food", "Travel", "Shopping",
        "Education", "Salary",
        "Pocket Money", "Other"
    ],
    width=350,
    height=42,
    corner_radius=10,
    border_color="#334155",
    button_color="#10B981",
    button_hover_color="#059669"
)

category_box.pack(pady=8)
category_box.set("Food")


# AMOUNT

amount_entry = ctk.CTkEntry(
    form,
    placeholder_text="₹ Enter amount",
    width=350,
    height=42,
    corner_radius=10,
    border_color="#334155"
)

amount_entry.pack(pady=8)


# DESCRIPTION

description_entry = ctk.CTkEntry(
    form,
    placeholder_text="Enter transaction description",
    width=350,
    height=42,
    corner_radius=10,
    border_color="#334155"
)

description_entry.pack(pady=8)


# ==========================================
# 5. SEARCH SECTION
# ==========================================

search_frame = ctk.CTkFrame(
    main_frame,
    fg_color="#1F2937",
    corner_radius=12
)

search_frame.pack(
    padx=30,
    pady=10,
    fill="x"
)

search_entry = ctk.CTkEntry(
    search_frame,
    placeholder_text="Search by ID, type, category or description...",
    height=42
)

search_entry.pack(
    side="left",
    padx=12,
    pady=12,
    expand=True,
    fill="x"
)


# ==========================================
# 6. TRANSACTION HISTORY HEADING
# ==========================================

history_title = ctk.CTkLabel(
    main_frame,
    text="Transaction History",
    font=("Arial", 22, "bold"),
    text_color="white"
)

history_title.pack(pady=(12, 5))


# ==========================================
# 7. TABLE FRAME AND STYLE
# ==========================================

table_frame = ctk.CTkFrame(
    main_frame,
    fg_color="#1F2937",
    corner_radius=12,
    height=350
)

table_frame.pack_propagate(False)

table_frame.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)


# Configure table appearance

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="#1F2937",
    foreground="white",
    fieldbackground="#1F2937",
    rowheight=35,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background="#16A34A",
    foreground="white",
    font=("Arial", 11, "bold"),
    relief="flat"
)

style.map(
    "Treeview",
    background=[
        ("selected", "#2563EB")
    ],
    foreground=[
        ("selected", "white")
    ]
)


# Table columns

columns = (
    "ID",
    "Type",
    "Category",
    "Amount",
    "Description",
    "Date"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=8
)


# Configure headings

for column in columns:

    table.heading(
        column,
        text=column
    )

    table.column(
        column,
        width=145,
        minwidth=80,
        anchor="center"
    )


# Vertical scrollbar

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

table.configure(
    yscrollcommand=scrollbar.set
)

table.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(10, 0),
    pady=10
)

table.configure(height=8)

scrollbar.pack(
    side="right",
    fill="y",
    padx=(0, 10),
    pady=10
)


# ==========================================
# 8. LOAD TRANSACTIONS
# ==========================================

def load_transactions():

    con = None
    cursor = None

    try:

        # Clear existing table

        for row in table.get_children():
            table.delete(row)

        con = connect_database()
        cursor = con.cursor()

        # Fetch specific columns

        cursor.execute("""
            SELECT
                id,
                type,
                category,
                amount,
                description,
                transaction_date
            FROM transactions
            ORDER BY id DESC
        """)

        records = cursor.fetchall()

        # Display records

        for record in records:

            table.insert(
                "",
                "end",
                values=record
            )

        print("Transactions loaded:", len(records))

    except Exception as e:

        messagebox.showerror(
            "Loading Error",
            str(e)
        )

    finally:

        if cursor:
            cursor.close()

        if con:
            con.close()


# ==========================================
# 9. SEARCH TRANSACTIONS
# ==========================================

def search_transactions():

    keyword = search_entry.get().strip()

    con = None
    cursor = None

    try:

        # Clear old results

        for row in table.get_children():
            table.delete(row)

        con = connect_database()
        cursor = con.cursor()

        search_value = "%" + keyword + "%"

        query = """
            SELECT
                id,
                type,
                category,
                amount,
                description,
                transaction_date
            FROM transactions
            WHERE CAST(id AS CHAR) LIKE %s
            OR type LIKE %s
            OR category LIKE %s
            OR description LIKE %s
            ORDER BY id DESC
        """

        cursor.execute(
            query,
            (
                search_value,
                search_value,
                search_value,
                search_value
            )
        )

        records = cursor.fetchall()

        for record in records:

            table.insert(
                "",
                "end",
                values=record
            )

        if not records:

            messagebox.showinfo(
                "Search",
                "No matching transactions found!"
            )

    except Exception as e:

        messagebox.showerror(
            "Search Error",
            str(e)
        )

    finally:

        if cursor:
            cursor.close()

        if con:
            con.close()


# ==========================================
# 10. CLEAR SEARCH
# ==========================================

def clear_search():

    search_entry.delete(0, "end")

    load_transactions()


# ==========================================
# 11. UPDATE DASHBOARD
# ==========================================

def update_dashboard():

    con = None
    cursor = None

    try:

        con = connect_database()
        cursor = con.cursor()

        # Calculate income

        cursor.execute("""
            SELECT SUM(amount)
            FROM transactions
            WHERE type = 'Income'
        """)

        income = cursor.fetchone()[0] or 0

        # Calculate expenses

        cursor.execute("""
            SELECT SUM(amount)
            FROM transactions
            WHERE type = 'Expense'
        """)

        expenses = cursor.fetchone()[0] or 0

        # Calculate balance

        balance = income - expenses

        # Update dashboard cards

        income_value.configure(
            text=f"₹{income:.2f}"
        )

        expense_value.configure(
            text=f"₹{expenses:.2f}"
        )

        balance_value.configure(
            text=f"₹{balance:.2f}"
        )

    except Exception as e:

        messagebox.showerror(
            "Dashboard Error",
            str(e)
        )

    finally:

        if cursor:
            cursor.close()

        if con:
            con.close()


# ==========================================
# 12. ADD TRANSACTION
# ==========================================

def add_transaction():

    transaction_type = type_box.get()
    category = category_box.get()
    amount = amount_entry.get().strip()
    description = description_entry.get().strip()

    # Validate amount

    try:

        amount = float(amount)

        if amount <= 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Invalid Amount",
            "Please enter a valid positive amount!"
        )

        return

    con = None
    cursor = None

    try:

        con = connect_database()
        cursor = con.cursor()

        query = """
            INSERT INTO transactions
            (
                type,
                category,
                amount,
                description,
                transaction_date
            )
            VALUES (%s, %s, %s, %s, CURDATE())
        """

        values = (
            transaction_type,
            category,
            amount,
            description
        )

        cursor.execute(
            query,
            values
        )

        con.commit()

        messagebox.showinfo(
            "Success",
            "Transaction added successfully!"
        )

        # Clear form

        amount_entry.delete(0, "end")
        description_entry.delete(0, "end")

        # Refresh application

        load_transactions()
        update_dashboard()

    except Exception as e:

        if con:
            con.rollback()

        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:

        if cursor:
            cursor.close()

        if con:
            con.close()


# ==========================================
# 13. DELETE TRANSACTION
# ==========================================

def delete_transaction():

    selected = table.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Please select a transaction first!"
        )

        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this transaction?"
    )

    if not confirm:
        return

    selected_item = table.item(selected[0])

    transaction_id = selected_item["values"][0]

    con = None
    cursor = None

    try:

        con = connect_database()
        cursor = con.cursor()

        cursor.execute(
            "DELETE FROM transactions WHERE id = %s",
            (transaction_id,)
        )

        con.commit()

        messagebox.showinfo(
            "Success",
            "Transaction deleted successfully!"
        )

        load_transactions()
        update_dashboard()

    except Exception as e:

        if con:
            con.rollback()

        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:

        if cursor:
            cursor.close()

        if con:
            con.close()


# ==========================================
# 14. BUTTONS
# ==========================================

add_button = ctk.CTkButton(
    form,
    text="＋  ADD TRANSACTION",
    width=350,
    height=48,
    corner_radius=12,
    fg_color="#10B981",
    hover_color="#059669",
    text_color="#FFFFFF",
    font=("Arial", 15, "bold"),
    command=add_transaction
)

add_button.pack(pady=20)


search_button = ctk.CTkButton(
    search_frame,
    text="SEARCH",
    width=110,
    height=42,
    corner_radius=10,
    fg_color="#16A34A",
    hover_color="#15803D",
    command=search_transactions
)

search_button.pack(
    side="right",
    padx=8,
    pady=12
)


clear_button = ctk.CTkButton(
    search_frame,
    text="CLEAR",
    width=85,
    height=42,
    corner_radius=10,
    fg_color="#374151",
    hover_color="#4B5563",
    command=clear_search
)

clear_button.pack(
    side="right",
    padx=5,
    pady=12
)


# Delete button below table

delete_button = ctk.CTkButton(
    main_frame,
    text="🗑 DELETE SELECTED TRANSACTION",
    width=280,
    height=40,
    corner_radius=10,
    fg_color="#DC2626",
    hover_color="#991B1B",
    command=delete_transaction
)

delete_button.pack(pady=10)


# ==========================================
# 15. INITIAL DISPLAY
# ==========================================

load_transactions()
update_dashboard()

# WAIT FOR WINDOW LAYOUT

app.update_idletasks()

print("TABLE WIDTH:", table.winfo_width())
print("TABLE HEIGHT:", table.winfo_height())
print("TABLE ROWS:", table.get_children())

print("FRAME WIDTH:", table_frame.winfo_width())
print("FRAME HEIGHT:", table_frame.winfo_height())


# ==========================================
# 16. START APPLICATION
# ==========================================

app.mainloop()
