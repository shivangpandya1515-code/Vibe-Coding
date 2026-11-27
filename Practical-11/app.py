
import tkinter as tk
from tkinter import ttk, messagebox


# Main application window
root = tk.Tk()
root.title("Student Management System")
root.geometry("850x550")
root.configure(bg="#f0f2f5")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 22, "bold"),
    bg="#263238",
    fg="white",
    pady=15
)
heading.pack(fill="x")

# Input frame
input_frame = tk.LabelFrame(
    root,
    text="Student Details",
    font=("Arial", 12, "bold"),
    bg="white",
    padx=20,
    pady=15
)
input_frame.pack(fill="x", padx=25, pady=20)

# Name
tk.Label(input_frame, text="Student Name:", bg="white",
         font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)

name_entry = tk.Entry(input_frame, font=("Arial", 11), width=25)
name_entry.grid(row=0, column=1, padx=10, pady=10)

# Email
tk.Label(input_frame, text="Email:", bg="white",
         font=("Arial", 11)).grid(row=0, column=2, padx=10, pady=10)

email_entry = tk.Entry(input_frame, font=("Arial", 11), width=25)
email_entry.grid(row=0, column=3, padx=10, pady=10)

# Course
tk.Label(input_frame, text="Course:", bg="white",
         font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=10)

course_entry = tk.Entry(input_frame, font=("Arial", 11), width=25)
course_entry.grid(row=1, column=1, padx=10, pady=10)


# Add student function
def add_student():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    course = course_entry.get().strip()

    if not name or not email or not course:
        messagebox.showwarning("Warning", "Please fill in all fields.")
        return

    if "@" not in email or "." not in email:
        messagebox.showwarning("Invalid Email", "Please enter a valid email.")
        return

    student_table.insert("", "end", values=(name, email, course))

    clear_fields()
    messagebox.showinfo("Success", "Student added successfully!")


# Clear input fields
def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)


# Delete selected student
def delete_student():
    selected_item = student_table.selection()

    if not selected_item:
        messagebox.showwarning("Warning", "Please select a student to delete.")
        return

    for item in selected_item:
        student_table.delete(item)

    messagebox.showinfo("Success", "Student deleted successfully!")


# Buttons
button_frame = tk.Frame(input_frame, bg="white")
button_frame.grid(row=1, column=2, columnspan=2, pady=10)

tk.Button(
    button_frame, text="Add Student",
    command=add_student, bg="#198754", fg="white",
    font=("Arial", 10, "bold"), width=13
).pack(side="left", padx=5)

tk.Button(
    button_frame, text="Clear",
    command=clear_fields, bg="#6c757d", fg="white",
    font=("Arial", 10, "bold"), width=10
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Delete Student",
    command=delete_student,
    bg="#dc3545",
    fg="white",
    font=("Arial", 10, "bold"),
    width=13
).pack(side="left", padx=5)


# Student records table
table_frame = tk.LabelFrame(
    root,
    text="Student Records",
    font=("Arial", 12, "bold"),
    bg="white",
    padx=15,
    pady=15
)
table_frame.pack(fill="both", expand=True, padx=25, pady=5)

columns = ("Name", "Email", "Course")

student_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=10
)

for column in columns:
    student_table.heading(column, text=column)
    student_table.column(column, width=240, anchor="center")

student_table.pack(fill="both", expand=True)


# Run application
root.mainloop()
