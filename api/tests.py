from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User
from apps.catalog.models import Product
from apps.core.schemas import LLMReply


class FakeLLM:
    def __init__(self, *a, **k):
        pass

    def ask_json(self, prompt, system=""):
        return LLMReply(answer="سلام، بله موجوده", confident=True)


class ApiTests(TestCase):
    def setUp(self):
        self.seller = User.objects.create_user("s1", password="x")
        self.settings = self.seller.settings
        Product.objects.create(seller=self.seller, name="شال", price=100000, stock=5)

    def test_chat_ok(self):
        with patch("apps.core.services.LLMClient", FakeLLM):
            r = self.client.post(
                reverse("api-chat"),
                {"widget_key": str(self.settings.widget_key), "customer_key": "c1", "message": "شال دارید؟"},
                content_type="application/json",
            )
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"answer": "سلام، بله موجوده", "confident": True, "order_created": False})

    def test_chat_invalid_key_404(self):
        r = self.client.post(
            reverse("api-chat"),
            {"widget_key": "00000000-0000-0000-0000-000000000000", "customer_key": "c1", "message": "x"},
            content_type="application/json",
        )
        self.assertEqual(r.status_code, 404)

    def test_chat_missing_fields_400(self):
        r = self.client.post(reverse("api-chat"), {}, content_type="application/json")
        self.assertEqual(r.status_code, 400)

    def test_widget_init(self):
        r = self.client.get(reverse("api-widget-init"), {"key": str(self.settings.widget_key)})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertEqual(len(data["products"]), 1)
        self.assertEqual(data["products"][0]["name"], "شال")
