from rest_framework.test import APITestCase
from .models import Student


class StudentTests(APITestCase):
    url = "/api/students/"
    data = {"name": "Shubham", "email": "shubham@example.com", "course": "MSc CS"}

    def test_crud(self):
        response = self.client.post(self.url, self.data, format="json")
        self.assertEqual(response.status_code, 201)
        pk = response.data["id"]
        detail = f"{self.url}{pk}/"
        self.assertEqual(Student.objects.get(pk=pk).name, "Shubham")
        self.assertEqual(len(self.client.get(self.url).data), 1)
        self.assertEqual(self.client.get(detail).data["email"], self.data["email"])
        updated = dict(self.data, name="Shubham Survase")
        self.assertEqual(self.client.put(detail, updated, format="json").status_code, 200)
        self.assertEqual(self.client.patch(detail, {"course": "Python"}, format="json").status_code, 200)
        student = Student.objects.get(pk=pk)
        self.assertEqual((student.name, student.course), ("Shubham Survase", "Python"))
        self.assertEqual(self.client.delete(detail).status_code, 204)
        self.assertFalse(Student.objects.filter(pk=pk).exists())
        self.assertEqual(self.client.get(detail).status_code, 404)

    def test_duplicate_email(self):
        Student.objects.create(**self.data)
        self.assertEqual(self.client.post(self.url, self.data, format="json").status_code, 400)

    def test_invalid_email(self):
        response = self.client.post(self.url, dict(self.data, email="invalid"), format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.data)
