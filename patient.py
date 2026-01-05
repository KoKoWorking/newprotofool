# patient.py
from person import Person

class Patient(Person):
    def __init__(self, patient_id, name, age, phone_number):
        super().__init__(patient_id, name, phone_number)  # استدعاء منشئ الفئة الأم
        self.age = age

    def get_patient_details(self):
        details = self.get_details()
        details["age"] = self.age
        return details

    def __str__(self):
        return f"Patient {super().__str__()}, Age: {self.age}"