from django.urls import path
from apps.panel import views

urlpatterns = [
    path('', views.dashboard_view, name='seller_dashboard'),
]
