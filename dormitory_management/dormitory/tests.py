import json

from django.test import Client, TestCase
from django.urls import reverse

from .models import DormBuilding, Room, Student


class CsrfProtectionTests(TestCase):
    def setUp(self):
        self.client = Client(enforce_csrf_checks=True)
        self.student = Student.objects.create(
            f_name="Ana", l_name="Cruz", gender="Female", email="ana@example.com",
            contact_number="09170000000", birthdate="2004-05-06",
        )
        building = DormBuilding.objects.create(building_name="North", building_loc="Campus")
        self.room = Room.objects.create(
            building=building, room_number=101, floor=1, room_type="Single", room_capacity=1,
        )

    def csrf_token(self):
        self.client.get(reverse("dashboard"))
        return self.client.cookies["csrftoken"].value

    def post(self, url, data, token=None):
        headers = {"HTTP_X_CSRFTOKEN": token} if token else {}
        return self.client.post(url, json.dumps(data), content_type="application/json", **headers)

    def student_data(self, first_name):
        return {
            "firstName": first_name, "lastName": "Cruz", "middleName": "", "gender": "Female",
            "email": "ana@example.com", "contactNumber": "09170000000", "birthdate": "2004-05-06",
        }

    def test_posts_without_the_token_are_rejected(self):
        sid = f"S{self.student.student_id}"
        rid = f"R{self.room.room_id}"
        urls = [
            reverse("add_student"),
            reverse("update_student", args=[sid]),
            reverse("delete_student", args=[sid]),
            reverse("assign_room"),
            reverse("update_room", args=[rid]),
        ]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.post(url, {}).status_code, 403)
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())

    def test_the_dashboard_token_lets_the_page_save(self):
        token = self.csrf_token()
        response = self.post(reverse("add_student"), self.student_data("Bea"), token)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["success"])

        sid = f"S{self.student.student_id}"
        response = self.post(reverse("update_student", args=[sid]), self.student_data("Anna"), token)
        self.assertTrue(response.json()["success"])
        self.student.refresh_from_db()
        self.assertEqual(self.student.f_name, "Anna")

    def test_reads_still_work_without_a_token(self):
        response = self.client.get(reverse("get_student", args=[f"S{self.student.student_id}"]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["student"]["f_name"], "Ana")
