import json
import os

# Define the filename for storing data
DATA_FILE = 'hospital_data.json'

class Person:
    def __init__(self, person_id, name, age, phone):
        self.person_id = person_id
        self.name = name
        self.age = age
        self.phone = phone

    def to_dict(self):
        return {
            "id": self.person_id,
            "name": self.name,
            "age": self.age,
            "phone": self.phone
        }

class Patient(Person):
    def __init__(self, person_id, name, age, phone):
        super().__init__(person_id, name, age, phone)

class Invoice:
    def __init__(self, invoice_id, patient_id, services, total_amount):
        self.invoice_id = invoice_id
        self.patient_id = patient_id
        self.services = services
        self.total_amount = total_amount

    def to_dict(self):
        return {
            "invoice_id": self.invoice_id,
            "patient_id": self.patient_id,
            "services": self.services,
            "total_amount": self.total_amount
        }

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    return {"patients": [], "invoices": []}

def save_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def display_menu():
    print("\nPlease choose an operation:")
    print("1. Add Patient")
    print("2. Show Patients")
    print("3. Edit Patient")
    print("4. Delete Patient")
    print("5. Search Patient by Name or ID")
    print("6. Sort Patients by Name or Age")
    print("7. Create Invoice")
    print("8. Show Invoices")
    print("9. Edit Invoice")
    print("10. Delete Invoice")
    print("11. Exit")

def add_patient(data):
    person_id = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = input("Enter Patient Age: ")
    
    while True:
        phone = input("Enter Patient Phone Number (9 digits, starts with 7): ")
        if len(phone) == 9 and phone[0] == '7' and phone.isdigit():
            break  # Exit the loop if the phone number is valid
        else:
            print("Invalid phone number. Must be 9 digits and start with 7. Please try again.")

    patient = Patient(person_id, name, age, phone)
    data['patients'].append(patient.to_dict())
    save_data(data)
    print("Patient added successfully.")

def show_patients(data):
    if not data['patients']:
        print("No patients found.")
        return
    for patient in data['patients']:
        print(patient)

def edit_patient(data):
    person_id = input("Enter Patient ID to edit: ")
    for patient in data['patients']:
        if patient['id'] == person_id:
            name = input("Enter new Patient Name (leave blank to keep current): ")
            age = input("Enter new Patient Age (leave blank to keep current): ")
            phone = input("Enter new Patient Phone Number (leave blank to keep current): ")
            if len(phone) != 0 and (len(phone) != 9 or phone[0] != '7'):
                print("Invalid phone number. Must be 9 digits and start with 7.")
                return
            if name:
                patient['name'] = name
            if age:
                patient['age'] = age
            if phone:
                patient['phone'] = phone
            save_data(data)
            print("Patient updated successfully.")
            return
    print("Patient not found.")

def delete_patient(data):
    person_id = input("Enter Patient ID to delete: ")
    for patient in data['patients']:
        if patient['id'] == person_id:
            data['patients'].remove(patient)
            save_data(data)
            print("Patient deleted successfully.")
            return
    print("Patient not found.")

def search_patient(data):
    search_term = input("Enter Patient Name or ID to search: ")
    found_patients = [patient for patient in data['patients'] if search_term in (patient['name'], patient['id'])]
    if not found_patients:
        print("No patients found.")
    for patient in found_patients:
        print(patient)

def sort_patients(data):
    sort_by = input("Sort by Name or Age? ").lower()
    if sort_by == 'name':
        sorted_patients = sorted(data['patients'], key=lambda x: x['name'])
    elif sort_by == 'age':
        sorted_patients = sorted(data['patients'], key=lambda x: x['age'])
    else:
        print("Invalid choice.")
        return
    for patient in sorted_patients:
        print(patient)

def create_invoice(data):
    invoice_id = input("Enter Invoice ID: ")
    patient_id = input("Enter Patient ID: ")
    services = input("Enter Services (comma-separated): ").split(',')
    total_amount = input("Enter Total Amount: ")
    invoice = Invoice(invoice_id, patient_id, services, total_amount)
    data['invoices'].append(invoice.to_dict())
    save_data(data)
    print("Invoice created successfully.")

def show_invoices(data):
    if not data['invoices']:
        print("No invoices found.")
        return
    for invoice in data['invoices']:
        print(invoice)

def edit_invoice(data):
    invoice_id = input("Enter Invoice ID to edit: ")
    for invoice in data['invoices']:
        if invoice['invoice_id'] == invoice_id:
            patient_id = input("Enter new Patient ID (leave blank to keep current): ")
            services = input("Enter new Services (leave blank to keep current): ")
            total_amount = input("Enter new Total Amount (leave blank to keep current): ")
            if patient_id:
                invoice['patient_id'] = patient_id
            if services:
                invoice['services'] = services.split(',')
            if total_amount:
                invoice['total_amount'] = total_amount
            save_data(data)
            print("Invoice updated successfully.")
            return
    print("Invoice not found.")

def delete_invoice(data):
    invoice_id = input("Enter Invoice ID to delete: ")
    for invoice in data['invoices']:
        if invoice['invoice_id'] == invoice_id:
            data['invoices'].remove(invoice)
            save_data(data)
            print("Invoice deleted successfully.")
            return
    print("Invoice not found.")

def main():
    data = load_data()
    while True:
        display_menu()
        choice = input("Enter your choice (1-11): ")

        if choice == "1":
            add_patient(data)
        elif choice == "2":
            show_patients(data)
        elif choice == "3":
            edit_patient(data)
        elif choice == "4":
            delete_patient(data)
        elif choice == "5":
            search_patient(data)
        elif choice == "6":
            sort_patients(data)
        elif choice == "7":
            create_invoice(data)
        elif choice == "8":
            show_invoices(data)
        elif choice == "9":
            edit_invoice(data)
        elif choice == "10":
            delete_invoice(data)
        elif choice == "11":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main() 