import tkinter as tk
from tkinter import messagebox
import mysql.connector as mysql

try:
    db = mysql.connect(
        user='root',
        password='Hariomsinh1508',
        host='localhost',
        port=3306,
        database='demo'
    )
    if db.is_connected():
        print("Connected Successfully")
except Exception as e:
    print("Connection error:", e)

cur = db.cursor()

try:
    sql = """CREATE TABLE IF NOT EXISTS student(
        enr_no VARCHAR(20) PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        cpi FLOAT NOT NULL
    )"""
    cur.execute(sql)
except Exception as e:
    print("Table creation error:", e)

# GUI 
root = tk.Tk()
root.title("Student Database System")
root.geometry("700x500")

root.eval('tk::PlaceWindow . center')

main_frame = tk.Frame(root)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

def clear_fields():
    enr_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    cpi_entry.delete(0, tk.END)
    enr_entry.focus()


def insert_data():
    try:
        enr_no = enr_entry.get()
        name = name_entry.get()
        cpi = float(cpi_entry.get())

        sql = "INSERT INTO student VALUES (%s,%s,%s)"
        cur.execute(sql, (enr_no, name, cpi))
        db.commit()

        messagebox.showinfo("Success", "Student added successfully")
        clear_fields()
        view_data()

    except Exception as e:
        db.rollback()
        messagebox.showerror("Error", e)


def delete_data():
    try:
        enr_no = enr_entry.get()

        cur.execute("SELECT * FROM student WHERE enr_no=%s", (enr_no,))
        if cur.fetchone() is None:
            messagebox.showwarning("Not Found", "Enrollment not found")
            return

        cur.execute("DELETE FROM student WHERE enr_no=%s", (enr_no,))
        db.commit()

        messagebox.showinfo("Deleted", "Record deleted")
        clear_fields()
        view_data()

    except Exception as e:
        db.rollback()
        messagebox.showerror("Error", e)


def update_data():
    try:
        enr_no = enr_entry.get()

        cur.execute("SELECT * FROM student WHERE enr_no=%s", (enr_no,))
        if cur.fetchone() is None:
            messagebox.showwarning("Not Found", "Enrollment not found")
            return

        updates = []
        values = []

        if name_entry.get():
            updates.append("name=%s")
            values.append(name_entry.get())

        if cpi_entry.get():
            updates.append("cpi=%s")
            values.append(float(cpi_entry.get()))

        if not updates:
            messagebox.showinfo("No Change", "Nothing to update")
            return

        sql = f"UPDATE student SET {', '.join(updates)} WHERE enr_no=%s"
        values.append(enr_no)

        cur.execute(sql, tuple(values))
        db.commit()

        messagebox.showinfo("Updated", "Record updated")
        clear_fields()
        view_data()

    except Exception as e:
        db.rollback()
        messagebox.showerror("Error", e)


def view_data():
    output_box.delete(1.0, tk.END)
    try:
        cur.execute("SELECT * FROM student")
        data = cur.fetchall()

        if not data:
            output_box.insert(tk.END, "No records found\n")
            return

        output_box.insert(tk.END, f"{'Enrollment':<15}{'Name':<25}{'CPI'}\n")
        output_box.insert(tk.END, "-"*50 + "\n")

        for row in data:
            output_box.insert(
                tk.END,
                f"{row[0]:<15}{row[1]:<25}{row[2]}\n"
            )

    except Exception as e:
        output_box.insert(tk.END, f"Error: {e}\n")

# FORM LAYOUT

tk.Label(main_frame, text="Enrollment No").grid(row=0, column=0, padx=15, pady=8)
tk.Label(main_frame, text="Name").grid(row=1, column=0, padx=15, pady=8)
tk.Label(main_frame, text="CPI").grid(row=2, column=0, padx=15, pady=8)

enr_entry = tk.Entry(main_frame, width=25)
name_entry = tk.Entry(main_frame, width=25)
cpi_entry = tk.Entry(main_frame, width=25)

enr_entry.grid(row=0, column=1)
name_entry.grid(row=1, column=1)
cpi_entry.grid(row=2, column=1)

# Buttons
tk.Button(main_frame, text="Add", width=12, command=insert_data)\
    .grid(row=3, column=0, pady=8)

tk.Button(main_frame, text="Delete", width=12, command=delete_data)\
    .grid(row=3, column=1, pady=8)

tk.Button(main_frame, text="Update", width=12, command=update_data)\
    .grid(row=4, column=0, pady=8)

tk.Button(main_frame, text="View All", width=12, command=view_data)\
    .grid(row=4, column=1, pady=8)

# Output box
output_box = tk.Text(main_frame, height=12, width=60)
output_box.grid(row=5, column=0, columnspan=2, pady=15)

view_data()
root.mainloop()

cur.close()
db.close()