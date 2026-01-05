class Treatment:
    def __init__(self, treatment_id, patient_id, doctor_id, treatment_plan):
        self.treatment_id = treatment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.treatment_plan = treatment_plan

    def get_treatment_details(self):
        return f"Treatment ID: {self.treatment_id}, Plan: {self.treatment_plan}"