from dataclasses import dataclass

from apps.chat.models import Conversation, Message
from apps.orders.models import Order

from .llm import LLMClient, LLMError
from .prompts import build_system_prompt, build_user_prompt
from .retrieval import retrieve_products
from .schemas import OrderIntent

HISTORY_LIMIT = 10


@dataclass
class ChatResult:
    answer: str
    confident: bool
    order_intent: OrderIntent | None = None


class ChatService:
    """نقطه‌ی ورود واحد برای پاسخ به پیام مشتری."""

    def __init__(self, llm: LLMClient | None = None):
        self.llm = llm or LLMClient()

    def handle_message(self, seller, customer_key: str, text: str) -> ChatResult:
        text = text.strip()
        if not text:
            return ChatResult(answer="پیام خالی است.", confident=False)

        conversation, _ = Conversation.objects.get_or_create(
            seller=seller, customer_key=customer_key
        )
        history = list(
            conversation.messages.order_by("-created_at").values("role", "content")[:HISTORY_LIMIT]
        )[::-1]

        Message.objects.create(conversation=conversation, role=Message.Role.CUSTOMER, content=text)

        seller_settings = getattr(seller, "settings", None)
        products = retrieve_products(seller, text)
        system = build_system_prompt(seller_settings, products)
        user = build_user_prompt(history, text)

        try:
            reply = self.llm.ask_json(user, system=system)
        except LLMError:
            reply = None

        if reply is None:
            result = ChatResult(
                answer="الان نمی‌تونم جواب بدم؛ پیامت رو به فروشنده می‌رسونم.",
                confident=False,
            )
        else:
            result = ChatResult(
                answer=reply.answer,
                confident=reply.confident,
                order_intent=(
                    reply.order_intent
                    if reply.order_intent and reply.order_intent.items
                    else None
                ),
            )

        Message.objects.create(
            conversation=conversation,
            role=Message.Role.ASSISTANT,
            content=result.answer,
            confident=result.confident,
        )

        if result.order_intent:
            Order.objects.create(
                seller=seller,
                conversation=conversation,
                customer_key=customer_key,
                items=[i.model_dump() for i in result.order_intent.items],
                address=result.order_intent.address,
                status=Order.Status.PENDING,
            )

        return result
