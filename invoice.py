# invoice.py
class Invoice:
    def __init__(self, invoice_id, patient_id, services, total_amount):
        self.invoice_id = invoice_id
        self.patient_id = patient_id
        self.services = services  # قائمة بالخدمات التي تم تقديمها
        self.total_amount = total_amount  # المبلغ الإجمالي

    def get_invoice_details(self):
        return {
            "invoice_id": self.invoice_id,
            "patient_id": self.patient_id,
            "services": self.services,
            "total_amount": self.total_amount
        }

    def __str__(self):
        return f"Invoice ID: {self.invoice_id}, Patient ID: {self.patient_id}, Total Amount: {self.total_amount}\nServices: {self.services}"