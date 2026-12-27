from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    product_name: str
    quantity: int = Field(default=1, ge=1)


class OrderIntent(BaseModel):
    items: list[OrderItem] = Field(default_factory=list)
    address: str = ""
    customer_phone: str = ""


class LLMReply(BaseModel):
    answer: str
    confident: bool = True
    order_intent: OrderIntent | None = None
