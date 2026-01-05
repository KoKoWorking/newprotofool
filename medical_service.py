class MedicalService:
    def __init__(self, service_id, service_name, cost):
        self.service_id = service_id
        self.service_name = service_name
        self.cost = cost

    def get_service_details(self):
        return f"Service: {self.service_name}, Cost: {self.cost}"