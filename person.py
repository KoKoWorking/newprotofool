# person.py
class Person:
    def __init__(self, person_id, name, phone_number):
        self.person_id = person_id
        self.name = name
        self.phone_number = phone_number

    def get_details(self):
        return {
            "person_id": self.person_id,
            "name": self.name,
            "phone_number": self.phone_number
        }

    def __str__(self):
        return f"ID: {self.person_id}, Name: {self.name}, Phone: {self.phone_number}" 