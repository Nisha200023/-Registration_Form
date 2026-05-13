import tkinter as tk
from tkinter import messagebox
import mysql.connector

screen = tk.Tk()
screen.title("Registration Form")
screen.geometry("500x500")

def register():
    name = name_info.get()
    age = age_info.get()
    phone = mob_info.get()
    email = email_info.get()
    gender = gender_info.get()
    address = address_info.get()

    if name == "" or age == "" or phone == "" or email == "" or gender == "" or address == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="70338",
            database="registration_db"
        )

        cursor = conn.cursor()

        query = """INSERT INTO users 
                   (name, age, phone, email, gender, address) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""

        values = (name, age, phone, email, gender, address)

        cursor.execute(query, values)
        conn.commit()

        messagebox.showinfo("Success", "Data saved successfully!")

        conn.close()
        clear()

    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", str(e))


def clear():
    name_Entry.delete(0, "end")
    age_Entry.delete(0, "end")
    mobile_Entry.delete(0, "end")
    email_Entry.delete(0, "end")
    gender_Entry.delete(0, "end")
    address_Entry.delete(0, "end")


tk.Label(screen, text="Registration Form", font=("Arial", 20, "bold"),
         bg="blue", fg="white").pack(fill="x")

name_info = tk.StringVar()
age_info = tk.StringVar()
mob_info = tk.StringVar()
email_info = tk.StringVar()
gender_info = tk.StringVar()
address_info = tk.StringVar()

tk.Label(screen, text="Name").place(x=50, y=80)
name_Entry = tk.Entry(screen, textvariable=name_info)
name_Entry.place(x=150, y=80)

tk.Label(screen, text="Age").place(x=50, y=120)
age_Entry = tk.Entry(screen, textvariable=age_info)
age_Entry.place(x=150, y=120)

tk.Label(screen, text="Phone").place(x=50, y=160)
mobile_Entry = tk.Entry(screen, textvariable=mob_info)
mobile_Entry.place(x=150, y=160)

tk.Label(screen, text="Email").place(x=50, y=200)
email_Entry = tk.Entry(screen, textvariable=email_info)
email_Entry.place(x=150, y=200)

tk.Label(screen, text="Gender").place(x=50, y=240)
gender_Entry = tk.Entry(screen, textvariable=gender_info)
gender_Entry.place(x=150, y=240)

tk.Label(screen, text="Address").place(x=50, y=280)
address_Entry = tk.Entry(screen, textvariable=address_info)
address_Entry.place(x=150, y=280)

tk.Button(screen, text="Register", command=register).place(x=150, y=350)
tk.Button(screen, text="Clear", command=clear).place(x=250, y=350)

screen.mainloop()