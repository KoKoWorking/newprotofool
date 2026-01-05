class Appointment:
    def __init__(self, appointment_id, patient, doctor, date, time):
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def get_details(self):
        return f"Appointment ID: {self.appointment_id}, Patient: {self.patient.name}, Doctor: {self.doctor.name}, Date: {self.date}, Time: {self.time}"

    def update_details(self, date=None, time=None):
        if date:
            self.date = date
        if time:
            self.time = time

    def __dict__(self):
        return {
            "appointment_id": self.appointment_id,
            "patient": self.patient.__dict__(),
            "doctor": self.doctor.__dict__(),
            "date": self.date,
            "time": self.time
        }