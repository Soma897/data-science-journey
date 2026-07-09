# a=37

# b=5

# print("reminder when A is devided by B is  ", a%b)


# #problen 2

# a =input ("inter the value of a:")
# print(type(a))


# #problen 3

# a=int(input("enter number 1:"))
# b=int(input("enter number2 "))
# print("a is greater then b is", a>b)

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

class Customer:
    def _init_(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def _str_(self):
        return f"{self.name}, {self.phone}, {self.email}"

class Appointment:
    def _init_(self, customer, service, date, time):
        self.customer = customer
        self.service = service
        self.date = date
        self.time = time

    def _str_(self):
        return f"{self.customer.name} - {self.service} on {self.date} at {self.time}"

class Salon:
    def _init_(self):
        self.customers = []
        self.appointments = []
        self.services = {"Haircut": 20, "Hair Color": 50, "Manicure": 30, "Pedicure": 30}

    def add_customer(self, name, phone, email):
        new_customer = Customer(name, phone, email)
        self.customers.append(new_customer)

    def get_customer_names(self):
        return [c.name for c in self.customers]

    def schedule_appointment(self, customer_name, service, date, time):
        customer = next((c for c in self.customers if c.name == customer_name), None)
        if customer:
            appointment = Appointment(customer, service, date, time)
            self.appointments.append(appointment)
            return True
        else:
            return False

    def get_appointments(self):
        return [str(app) for app in self.appointments]

    def generate_bill(self, customer_name, service):
        customer = next((c for c in self.customers if c.name == customer_name), None)
        if customer and service in self.services:
            return self.services[service]
        return None

class SalonApp:
    def _init_(self, root, salon):
        self.root = root
        self.salon = salon
        self.root.title("Salon Management System")
        self.root.geometry("600x400")
        self.create_widgets()
        self.update_customer_dropdown()

    def create_widgets(self):
        self.tab_control = ttk.Notebook(self.root)

        self.tab_add_customer = ttk.Frame(self.tab_control)
        self.tab_schedule = ttk.Frame(self.tab_control)
        self.tab_view_appointments = ttk.Frame(self.tab_control)

        self.tab_control.add(self.tab_add_customer, text="Add Customer")
        self.tab_control.add(self.tab_schedule, text="Schedule Appointment")
        self.tab_control.add(self.tab_view_appointments, text="View Appointments")

        self.tab_control.pack(expand=1, fill="both")

        self.create_add_customer_tab()
        self.create_schedule_appointment_tab()
        self.create_view_appointments_tab()

    def create_add_customer_tab(self):
        label_name = tk.Label(self.tab_add_customer, text="Customer Name:")
        label_name.grid(row=0, column=0, padx=10, pady=5)
        self.entry_name = tk.Entry(self.tab_add_customer)
        self.entry_name.grid(row=0, column=1, padx=10, pady=5)

        label_phone = tk.Label(self.tab_add_customer, text="Phone:")
        label_phone.grid(row=1, column=0, padx=10, pady=5)
        self.entry_phone = tk.Entry(self.tab_add_customer)
        self.entry_phone.grid(row=1, column=1, padx=10, pady=5)

        label_email = tk.Label(self.tab_add_customer, text="Email:")
        label_email.grid(row=2, column=0, padx=10, pady=5)
        self.entry_email = tk.Entry(self.tab_add_customer)
        self.entry_email.grid(row=2, column=1, padx=10, pady=5)

        button_add = tk.Button(self.tab_add_customer, text="Add Customer", command=self.add_customer)
        button_add.grid(row=3, column=0, columnspan=2, pady=10)

    def add_customer(self):
        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()

        if name and phone and email:
            self.salon.add_customer(name, phone, email)
            self.update_customer_dropdown()
            messagebox.showinfo("Success", f"Customer {name} added successfully!")
            self.entry_name.delete(0, tk.END)
            self.entry_phone.delete(0, tk.END)
            self.entry_email.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please fill out all fields!")

    def create_schedule_appointment_tab(self):
        label_customer = tk.Label(self.tab_schedule, text="Customer Name:")
        label_customer.grid(row=0, column=0, padx=10, pady=5)
        self.combo_customer = ttk.Combobox(self.tab_schedule, state="readonly")
        self.combo_customer.grid(row=0, column=1, padx=10, pady=5)

        label_service = tk.Label(self.tab_schedule, text="Service:")
        label_service.grid(row=1, column=0, padx=10, pady=5)
        self.combo_service = ttk.Combobox(self.tab_schedule, state="readonly", values=list(self.salon.services.keys()))
        self.combo_service.grid(row=1, column=1, padx=10, pady=5)

        label_date = tk.Label(self.tab_schedule, text="Date (YYYY-MM-DD):")
        label_date.grid(row=2, column=0, padx=10, pady=5)
        self.entry_date = tk.Entry(self.tab_schedule)
        self.entry_date.grid(row=2, column=1, padx=10, pady=5)

        label_time = tk.Label(self.tab_schedule, text="Time (HH:MM AM/PM):")
        label_time.grid(row=3, column=0, padx=10, pady=5)
        self.entry_time = tk.Entry(self.tab_schedule)
        self.entry_time.grid(row=3, column=1, padx=10, pady=5)

        button_schedule = tk.Button(self.tab_schedule, text="Schedule Appointment", command=self.schedule_appointment)
        button_schedule.grid(row=4, column=0, columnspan=2, pady=10)

    def update_customer_dropdown(self):
        self.combo_customer['values'] = self.salon.get_customer_names()

    def schedule_appointment(self):
        customer_name = self.combo_customer.get().strip()
        service = self.combo_service.get().strip()
        date = self.entry_date.get().strip()
        time = self.entry_time.get().strip()

        if customer_name and service and date and time:
            success = self.salon.schedule_appointment(customer_name, service, date, time)
            if success:
                messagebox.showinfo("Success", f"Appointment scheduled for {customer_name}!")
                self.entry_date.delete(0, tk.END)
                self.entry_time.delete(0, tk.END)
                self.combo_customer.set('')
                self.combo_service.set('')
                self.refresh_appointments()
            else:
                messagebox.showwarning("Error", "Customer not found.")
        else:
            messagebox.showwarning("Input Error", "Please fill out all fields!")

    def create_view_appointments_tab(self):
        self.appointments_listbox = tk.Listbox(self.tab_view_appointments, height=10, width=50)
        self.appointments_listbox.pack(padx=10, pady=10)

        button_refresh = tk.Button(self.tab_view_appointments, text="Refresh", command=self.refresh_appointments)
        button_refresh.pack(pady=5)

    def refresh_appointments(self):
        self.appointments_listbox.delete(0, tk.END)
        for appointment in self.salon.get_appointments():
            self.appointments_listbox.insert(tk.END, appointment)

if __name__== "main":
    salon = Salon()
    root = tk.Tk()
    app = SalonApp(root, salon)
    root.mainloop()