class Hospital:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.patients = []
        self.doctors = []
        self.rooms = []

    def admit_patient(self, patient):
        self.patients.append(patient)
        print(f"Patient {patient.name} has been admitted.")

    def add_doctor(self, doctor):
        self.doctors.append(doctor)
        print(f"Doctor {doctor.name} has joined the hospital.")

    def assign_room(self, patient_id, room):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                return room.assign_room(patient_id)
        return "Patient not found!" 