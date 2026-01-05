class Department:
    def __init__(self, department_id, name, location):
        self.department_id = department_id
        self.name = name
        self.location = location

    def get_details(self):
        return f"Department ID: {self.department_id}, Name: {self.name}, Location: {self.location}"

    def update_details(self, name=None, location=None):
        if name:
            self.name = name
        if location:
            self.location = location

    def __dict__(self):
        return {
            "department_id": self.department_id,
            "name": self.name,
            "location": self.location
        } 