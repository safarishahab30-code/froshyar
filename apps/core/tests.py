from unittest.mock import patch

from django.test import TestCase

from apps.accounts.models import User
from apps.catalog.models import Product
from apps.chat.models import Conversation, Message
from apps.orders.models import Order

from .schemas import LLMReply, OrderIntent, OrderItem
from .services import ChatService


class FakeLLM:
    def __init__(self, reply=None, error=None):
        self.reply = reply
        self.error = error
        self.calls = []

    def ask_json(self, prompt, system=""):
        self.calls.append((prompt, system))
        if self.error:
            raise self.error
        return self.reply


class ChatServiceTests(TestCase):
    def setUp(self):
        self.seller = User.objects.create_user("s1", password="x")

    def test_answer_saved_and_history_used(self):
        llm = FakeLLM(LLMReply(answer="بله موجوده", confident=True))
        svc = ChatService(llm=llm)
        svc.handle_message(self.seller, "cust-1", "سلام")
        r = svc.handle_message(self.seller, "cust-1", "موجوده؟")

        self.assertEqual(r.answer, "بله موجوده")
        self.assertTrue(r.confident)
        conv = Conversation.objects.get(seller=self.seller, customer_key="cust-1")
        self.assertEqual(conv.messages.count(), 4)
        self.assertIn("سلام", llm.calls[1][0])
        self.assertIn("موجوده؟", llm.calls[1][0])

    def test_order_created_when_intent(self):
        llm = FakeLLM(LLMReply(
            answer="ثبت شد",
            confident=True,
            order_intent=OrderIntent(items=[OrderItem(product_name="شال", quantity=2)], address="تهران"),
        ))
        r = ChatService(llm=llm).handle_message(self.seller, "cust-2", "دو تا شال می‌خوام")
        self.assertTrue(r.confident)
        order = Order.objects.get(seller=self.seller)
        self.assertEqual(order.items, [{"product_name": "شال", "quantity": 2}])
        self.assertEqual(order.address, "تهران")

    def test_llm_error_gives_escalation_message(self):
        from .llm import LLMError
        r = ChatService(llm=FakeLLM(error=LLMError("down"))).handle_message(self.seller, "c", "سلام")
        self.assertFalse(r.confident)
        self.assertIn("فروشنده", r.answer)

    def test_empty_message(self):
        llm = FakeLLM(LLMReply(answer="x"))
        r = ChatService(llm=llm).handle_message(self.seller, "c", "   ")
        self.assertFalse(r.confident)
        self.assertEqual(llm.calls, [])

    def test_product_in_system_prompt(self):
        Product.objects.create(seller=self.seller, name="شال ابریشمی", price=250000, stock=3)
        llm = FakeLLM(LLMReply(answer="هست", confident=True))
        ChatService(llm=llm).handle_message(self.seller, "c", "شال ابریشمی دارید؟")
        self.assertIn("شال ابریشمی", llm.calls[0][1])
        self.assertIn("250,000", llm.calls[0][1])

    def test_unconfident_reply_saved(self):
        llm = FakeLLM(LLMReply(answer="نمی‌دونم", confident=False))
        r = ChatService(llm=llm).handle_message(self.seller, "c", "سوال عجیب")
        self.assertFalse(r.confident)
        m = Message.objects.get(role=Message.Role.ASSISTANT)
        self.assertFalse(m.confident)
