from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Ticket


class TicketModelTests(TestCase):
    def test_ticket_str(self) -> None:
        user = get_user_model().objects.create_user(username="test", password="123456Abc")
        ticket = Ticket.objects.create(
            title="Falla en login",
            description="No puedo ingresar con mi cuenta.",
            created_by=user,
        )
        self.assertIn("Falla en login", str(ticket))


class TicketViewsTests(TestCase):
    def setUp(self) -> None:
        self.user = get_user_model().objects.create_user(username="user", password="123456Abc")

    def test_redirect_to_login(self) -> None:
        response = self.client.get(reverse("ticket-list"))
        self.assertEqual(response.status_code, 302)
