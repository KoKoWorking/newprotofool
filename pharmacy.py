class Pharmacy:
    def __init__(self, pharmacy_id, medication_list):
        self.pharmacy_id = pharmacy_id
        self.medication_list = medication_list

    def check_medication(self, medication):
        if medication in self.medication_list:
            return f"Medication {medication} is available."
        return f"Medication {medication} is not available."