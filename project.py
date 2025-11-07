import tkinter as tk
from tkinter import messagebox
import pyodbc

def save_data():
    name = name_entry.get()
    age = age_entry.get()
    gender = gender_var.get()
    course = course_entry.get()
    contact = contact_entry.get()

    if name == "" or age == "" or gender == "" or course == "" or contact == "":
        messagebox.showwarning("Input Error", "Please fill all fields!")
        return

    try:
        # --- SQL Server Connection ---
        conn = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=ANKIT_JANGRA_1\SQLEXPRESS;'      # 👈 apna SQL Server name likh
            'DATABASE=KANNAN;'
            'Trusted_Connection=yes;'
        )

        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Students (name, age, gender, course, contact)
            VALUES (?, ?, ?, ?, ?)
        """, (name, age, gender, course, contact))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Student registered successfully!")
        clear_fields()

    except Exception as e:
        messagebox.showerror("Database Error", str(e))

def clear_fields():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    gender_var.set("")
    course_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)

# --- UI Design ---
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("400x400")
root.config(bg="#f0f0f0")

tk.Label(root, text="Student Registration", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

tk.Label(root, text="Name:", bg="#f0f0f0").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Age:", bg="#f0f0f0").pack()
age_entry = tk.Entry(root)
age_entry.pack()

tk.Label(root, text="Gender:", bg="#f0f0f0").pack()
gender_var = tk.StringVar()
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male", bg="#f0f0f0").pack()
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female", bg="#f0f0f0").pack()

tk.Label(root, text="Course:", bg="#f0f0f0").pack()
course_entry = tk.Entry(root)
course_entry.pack()

tk.Label(root, text="Contact:", bg="#f0f0f0").pack()
contact_entry = tk.Entry(root)
contact_entry.pack()

tk.Button(root, text="Save", command=save_data, bg="#4caf50", fg="white", width=10).pack(pady=10)
tk.Button(root, text="Clear", command=clear_fields, bg="#f44336", fg="white", width=10).pack()

root.mainloop()
