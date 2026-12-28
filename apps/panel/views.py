from django.shortcuts import render
from apps.catalog.models import Product
from apps.orders.models import Order

def dashboard_view(request):
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    pending_orders_count = Order.objects.filter(status=Order.Status.PENDING).count()
    recent_orders = Order.objects.order_by('-id')[:5]

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'pending_orders_count': pending_orders_count,
        'recent_orders': recent_orders,
    }
    return render(request, 'panel/dashboard.html', context)
