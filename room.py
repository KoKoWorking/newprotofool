class Room:
    def __init__(self, room_id, room_type, status='available'):
        self.room_id = room_id
        self.room_type = room_type
        self.status = status
        self.assigned_patient = None

    def assign_room(self, patient_id):
        if self.status == 'available':
            self.assigned_patient = patient_id
            self.status = 'occupied'
            return f"Room {self.room_id} assigned to patient {patient_id}."
        return f"Room {self.room_id} is already occupied."

    def release_room(self):
        if self.status == 'occupied':
            self.status = 'available'
            released_patient = self.assigned_patient
            self.assigned_patient = None
            return f"Room {self.room_id} released from patient {released_patient}."
        return f"Room {self.room_id} is already available." 