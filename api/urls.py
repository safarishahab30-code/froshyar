from django.urls import path

from . import views

urlpatterns = [
    path("chat/", views.chat, name="api-chat"),
    path("widget/init/", views.widget_init, name="api-widget-init"),
]
