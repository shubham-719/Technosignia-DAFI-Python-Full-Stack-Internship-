from django.test import TestCase
from rest_framework.test import APIClient

class StudentAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_hello_endpoint(self):
        response = self.client.get("/api/hello/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["message"], "Hello World!")

    def test_student_endpoint(self):
        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["total_students"], 3)
