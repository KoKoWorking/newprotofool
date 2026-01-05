class Billing:
    def __init__(self, bill_id, patient_id, treatment_charges, medicine_charges):
        self.bill_id = bill_id
        self.patient_id = patient_id
        self.treatment_charges = treatment_charges
        self.medicine_charges = medicine_charges
        self.total_amount = self.treatment_charges + self.medicine_charges

    def generate_bill(self):
        return f"Bill ID: {self.bill_id}, Patient ID: {self.patient_id}, Total Amount: {self.total_amount}"

    def apply_payment(self, amount_paid):
        if amount_paid >= self.total_amount:
            balance = amount_paid - self.total_amount
            return f"Payment successful! Balance is {balance}"
        else:
            remaining = self.total_amount - amount_paid
            return f"Payment incomplete! Remaining balance is {remaining}"

    def calculate_remaining_balance(self, amount_paid):
        if amount_paid >= self.total_amount:
            return amount_paid - self.total_amount
        else:
            return self.total_amount - amount_paid