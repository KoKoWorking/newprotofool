# doctor.py
from person import Person

class Doctor(Person):
    def __init__(self, doctor_id, name, specialty, phone_number):
        super().__init__(doctor_id, name, phone_number)  # استدعاء منشئ الفئة الأم
        self.specialty = specialty

    def get_doctor_details(self):
        details = self.get_details()
        details["specialty"] = self.specialty
        return details

    def __str__(self):
        return f"Doctor {super().__str__()}, Specialty: {self.specialty}"