import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox
from datetime import datetime
import random

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="hospital_db"
)

cursor = conn.cursor()
root = Tk()
root.title("Hospital Appointment System")
root.geometry("1200x700")
root.config(bg="#d9f3ff")

# ---------------- Doctor Data ----------------
doctor_details = {
    "Dr. Ram": {
        "specialist": "Cardiologist",
        "room": "101",
        "fees": "500"
    },
    "Dr. Priya": {
        "specialist": "Dermatologist",
        "room": "102",
        "fees": "600"
    },
    "Dr. Kumar": {
        "specialist": "Neurologist",
        "room": "103",
        "fees": "700"
    },
    "Dr. John": {
        "specialist": "Orthopedic",
        "room": "104",
        "fees": "550"
    },
    "Dr. Meena": {
        "specialist": "Pediatrician",
        "room": "105",
        "fees": "450"
    }
}

# ---------------- Functions ----------------

def generate_token():
    token = random.randint(1000, 9999)
    token_entry.delete(0, END)
    token_entry.insert(0, token)

def fill_doctor_details(event):
    selected_doctor = doctor_combo.get()

    details = doctor_details[selected_doctor]

    specialist_var.set(details["specialist"])
    room_var.set(details["room"])
    fees_var.set(details["fees"])

    
def save_data():

    if patient_entry.get() == "" or doctor_combo.get() == "":
        messagebox.showerror("Error", "Please fill all required fields")
        return

    # Save into MySQL
    cursor.execute("""
    INSERT INTO appointments
    (token, patient_name, gender, age, phone,
    appointment_date, doctor, specialist, room, fees)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        token_entry.get(),
        patient_entry.get(),
        gender_var.get(),
        age_entry.get(),
        phone_entry.get(),
        appointment_entry.get(),
        doctor_combo.get(),
        specialist_var.get(),
        room_var.get(),
        fees_var.get()
    ))

    conn.commit()

    # Show in Treeview
    tree.insert("", END, values=(
        token_entry.get(),
        patient_entry.get(),
        gender_var.get(),
        age_entry.get(),
        phone_entry.get(),
        appointment_entry.get(),
        doctor_combo.get(),
        specialist_var.get(),
        room_var.get(),
        fees_var.get()
    ))

    messagebox.showinfo("Success", "Appointment Saved Successfully")
    clear_data()

def fetch_data():

    cursor.execute("SELECT * FROM appointments")
    rows = cursor.fetchall()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", END, values=row)

def delete_data():
    print("Delete button clicked")

    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a record to delete")
        return

    item = tree.item(selected[0])

    token = item["values"][0]
    print("Selected Item:", item)
    print("Token:", token, type(token))
    cursor.execute(
        "DELETE FROM appointments WHERE token=%s",
        (token,)
    )
    print("Rows Deleted:", cursor.rowcount)
    conn.commit()

    tree.delete(selected[0])

    messagebox.showinfo(
        "Success",
        "Record Deleted Successfully"
    )

def clear_data():
    token_entry.delete(0, END)
    patient_entry.delete(0, END)
    age_entry.delete(0, END)
    phone_entry.delete(0, END)
    appointment_entry.delete(0, END)

    doctor_combo.set("")

    specialist_var.set("")
    room_var.set("")
    fees_var.set("")

    gender_var.set("Male")

def delete_data():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a record to delete")
        return

    tree.delete(selected)
    messagebox.showinfo("Deleted", "Record Deleted")

# ---------------- Title ----------------

title = Label(
    root,
    text="Hospital Appointment System",
    font=("Times New Roman", 24, "bold"),
    bg="#003366",
    fg="white",
    pady=10
)
title.pack(fill=X)

# ---------------- Main Frame ----------------

main_frame = Frame(root, bg="#d9f3ff")
main_frame.pack(pady=10)

# ---------------- Form Frame ----------------

form_frame = LabelFrame(
    main_frame,
    text="Appointment Details",
    font=("Times New Roman", 14, "bold"),
    bg="#d9f3ff",
    padx=20,
    pady=20
)

form_frame.grid(row=0, column=0, padx=20)

# Variables
specialist_var = StringVar()
room_var = StringVar()
fees_var = StringVar()
gender_var = StringVar(value="Male")

# Token Number
Label(form_frame, text="Token Number",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=0, column=0, sticky="w", pady=8)

token_entry = Entry(form_frame, width=30)
token_entry.grid(row=0, column=1)

Button(form_frame, text="Generate",
       command=generate_token,
       bg="blue", fg="white").grid(row=0, column=2, padx=5)

# Patient Name
Label(form_frame, text="Patient Name",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=1, column=0, sticky="w", pady=8)

patient_entry = Entry(form_frame, width=35)
patient_entry.grid(row=1, column=1)

# Gender
Label(form_frame, text="Gender",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=2, column=0, sticky="w", pady=8)

gender_frame = Frame(form_frame, bg="#d9f3ff")
gender_frame.grid(row=2, column=1, sticky="w")

Radiobutton(gender_frame, text="Male",
            variable=gender_var,
            value="Male",
            bg="#d9f3ff").pack(side=LEFT)

Radiobutton(gender_frame, text="Female",
            variable=gender_var,
            value="Female",
            bg="#d9f3ff").pack(side=LEFT)

# Age
Label(form_frame, text="Age",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=3, column=0, sticky="w", pady=8)

age_entry = Entry(form_frame, width=35)
age_entry.grid(row=3, column=1)

# Phone Number
Label(form_frame, text="Phone Number",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=4, column=0, sticky="w", pady=8)

phone_entry = Entry(form_frame, width=35)
phone_entry.grid(row=4, column=1)

# Appointment Date
Label(form_frame, text="Appointment Date",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=5, column=0, sticky="w", pady=8)

appointment_entry = Entry(form_frame, width=35)
appointment_entry.grid(row=5, column=1)

appointment_entry.insert(0, datetime.now().strftime("%d-%m-%Y"))

# Doctor Name
Label(form_frame, text="Doctor Name",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=6, column=0, sticky="w", pady=8)

doctor_combo = ttk.Combobox(
    form_frame,
    values=list(doctor_details.keys()),
    width=32
)

doctor_combo.grid(row=6, column=1)
doctor_combo.bind("<<ComboboxSelected>>", fill_doctor_details)

# Specialist
Label(form_frame, text="Specialist",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=7, column=0, sticky="w", pady=8)

Entry(form_frame,
      textvariable=specialist_var,
      state="readonly",
      width=35).grid(row=7, column=1)

# Room Number
Label(form_frame, text="Room Number",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=8, column=0, sticky="w", pady=8)

Entry(form_frame,
      textvariable=room_var,
      state="readonly",
      width=35).grid(row=8, column=1)

# Fees
Label(form_frame, text="Consultation Fees",
      font=("Arial", 11, "bold"),
      bg="#d9f3ff").grid(row=9, column=0, sticky="w", pady=8)

Entry(form_frame,
      textvariable=fees_var,
      state="readonly",
      width=35).grid(row=9, column=1)

# ---------------- Buttons ----------------

btn_frame = Frame(form_frame, bg="#d9f3ff")
btn_frame.grid(row=10, columnspan=3, pady=20)

Button(btn_frame,
       text="Save",
       width=12,
       bg="green",
       fg="white",
       font=("Arial", 11, "bold"),
       command=save_data).grid(row=0, column=0, padx=10)

Button(btn_frame,
       text="Clear",
       width=12,
       bg="orange",
       fg="white",
       font=("Arial", 11, "bold"),
       command=clear_data).grid(row=0, column=1, padx=10)

Button(btn_frame,
       text="Delete",
       width=12,
       bg="red",
       fg="white",
       font=("Arial", 11, "bold"),
       command=delete_data).grid(row=0, column=2, padx=10)

# ---------------- Table ----------------

table_frame = Frame(main_frame)
table_frame.grid(row=0, column=1)

columns = (
    "Token", "Patient", "Gender", "Age",
    "Phone", "Date", "Doctor",
    "Specialist", "Room", "Fees"
)

tree = ttk.Treeview(table_frame,
                    columns=columns,
                    show="headings",
                    height=25)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.pack()

# Generate first token automatically
generate_token()
fetch_data()

root.mainloop()
