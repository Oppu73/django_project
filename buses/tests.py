from django.test import TestCase
from django.urls import reverse
from .models import Bus


class BusManagementTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_add_and_list_bus(self):
        response = self.client.post(reverse("add_bus"), {
            "bus_number": "KL-05-AB-1234",
            "route": "Kottayam - Changanassery",
            "driver_name": "Test Driver",
            "capacity": "50",
        })
        self.assertRedirects(response, reverse("bus_list"))
        self.assertEqual(Bus.objects.count(), 1)
        self.assertContains(self.client.get(reverse("bus_list")), "KL-05-AB-1234")
