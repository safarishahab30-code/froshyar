from apps.catalog.models import Product

SYSTEM_TEMPLATE = """تو «فروشیار»، دستیار فروش یک فروشگاه اینستاگرامی هستی.
فقط بر اساس اطلاعات محصولاتی که در ادامه می‌آید پاسخ بده. قیمت و موجودی را از خودت نساز.
اگر پاسخ را مطمئن نیستی یا محصولی در لیست نیست، confident را false بگذار و صادقانه بگو که فروشنده پاسخ می‌دهد.
لحن تو: {tone}.

محصولات فروشگاه:
{products}

پاسخ را فقط به صورت JSON با این ساختار بده:
{{"answer": "...", "confident": true, "order_intent": null}}
اگر مشتری صریحاً سفارش داد، order_intent را با items (نام محصول و تعداد)، address و customer_phone پر کن؛ در غیر این صورت null."""


def _format_products(products: list[Product]) -> str:
    if not products:
        return "(محصولی پیدا نشد)"
    lines = []
    for p in products:
        variants = f" | تنوع: {', '.join(map(str, p.variants))}" if p.variants else ""
        lines.append(
            f"- {p.name} | قیمت: {p.price:,} تومان | موجودی: {p.stock}{variants} | {p.description[:200]}"
        )
    return "\n".join(lines)


def build_system_prompt(settings, products: list[Product]) -> str:
    tone = settings.get_tone_display() if settings else "خودی و صمیمی"
    return SYSTEM_TEMPLATE.format(tone=tone, products=_format_products(products))


def build_user_prompt(history: list[dict], message: str) -> str:
    parts = []
    for h in history:
        parts.append(f"{h['role']}: {h['content']}")
    parts.append(f"customer: {message}")
    return "\n".join(parts)
