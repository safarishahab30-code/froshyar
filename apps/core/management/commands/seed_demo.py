from django.core.management.base import BaseCommand

from apps.accounts.models import User
from apps.catalog.models import Product


class Command(BaseCommand):
    help = "ساخت فروشنده و محصول نمونه برای تست"

    def handle(self, *args, **options):
        seller, created = User.objects.get_or_create(
            username="demo", defaults={"is_seller": True}
        )
        if created:
            seller.set_password("demo12345")
            seller.save()

        seller.profile.shop_name = "فروشگاه نمونه"
        seller.profile.save()

        if not seller.products.exists():
            Product.objects.create(
                seller=seller, name="شال ابریشمی", price=250000, stock=5,
                variants=["مشکی", "سفید"], description="شال نخی ابریشمی",
            )
            Product.objects.create(
                seller=seller, name="کیف دوشی", price=480000, stock=2,
                description="کیف چرم مصنوعی",
            )

        self.stdout.write("username: demo | password: demo12345")
        self.stdout.write(f"widget_key: {seller.settings.widget_key}")
