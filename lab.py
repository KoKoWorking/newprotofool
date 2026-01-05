class Lab:
    def __init__(self, lab_id, tests_available):
        self.lab_id = lab_id
        self.tests_available = tests_available

    def perform_test(self, test_name):
        if test_name in self.tests_available:
            return f"Test {test_name} performed successfully."
        return f"Test {test_name} is not available."