class Staff:
    def __init__(self, staff_id, name, role, salary):
        self.staff_id = staff_id
        self.name = name
        self.role = role
        self.salary = salary

    def get_staff_details(self):
        return f"Staff ID: {self.staff_id}, Name: {self.name}, Role: {self.role}, Salary: {self.salary}"