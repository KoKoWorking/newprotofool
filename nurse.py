# nurse.py
from person import Person

class Nurse(Person):
    def __init__(self, nurse_id, name, department, phone_number):
        super().__init__(nurse_id, name, phone_number)  # استدعاء منشئ الفئة الأم
        self.department = department

    def get_nurse_details(self):
        details = self.get_details()
        details["department"] = self.department
        return details

    def __str__(self):
        return f"Nurse {super().__str__()}, Department: {self.department}"