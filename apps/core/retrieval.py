from django.db.models import Q

from apps.catalog.models import Product

MAX_PRODUCTS = 5


def retrieve_products(seller, query: str, limit: int = MAX_PRODUCTS) -> list[Product]:
    """جست‌وجوی ساده‌ی محصولات فروشنده بر اساس کلمات کلیدی پرسش مشتری."""
    words = [w for w in query.replace("؟", " ").replace("?", " ").split() if len(w) >= 2]
    if not words:
        return []

    condition = Q()
    for w in words:
        condition |= Q(name__icontains=w) | Q(description__icontains=w)

    qs = Product.objects.filter(seller=seller, is_active=True).filter(condition)

    scored = []
    for p in qs[:50]:
        text = f"{p.name} {p.description}"
        score = sum(1 for w in words if w in text)
        scored.append((score, p))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in scored[:limit]]
