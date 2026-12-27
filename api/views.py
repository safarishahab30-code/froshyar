from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apps.accounts.models import SellerSettings
from apps.catalog.models import Product
from apps.core.services import ChatService

from .serializers import (
    ChatRequestSerializer,
    ChatResponseSerializer,
    ProductSerializer,
)


@api_view(["POST"])
@permission_classes([AllowAny])
def chat(request):
    s = ChatRequestSerializer(data=request.data)
    s.is_valid(raise_exception=True)
    seller_settings = get_object_or_404(SellerSettings, widget_key=s.validated_data["widget_key"])

    result = ChatService().handle_message(
        seller=seller_settings.user,
        customer_key=s.validated_data["customer_key"],
        text=s.validated_data["message"],
    )
    return Response(
        ChatResponseSerializer(
            {
                "answer": result.answer,
                "confident": result.confident,
                "order_created": bool(result.order_intent),
            }
        ).data
    )


@api_view(["GET"])
@permission_classes([AllowAny])
def widget_init(request):
    key = request.query_params.get("key")
    seller_settings = get_object_or_404(SellerSettings, widget_key=key)
    seller = seller_settings.user
    products = Product.objects.filter(seller=seller, is_active=True)
    profile = getattr(seller, "profile", None)
    return Response(
        {
            "shop_name": profile.shop_name if profile else "",
            "welcome_msg": seller_settings.welcome_msg,
            "tone": seller_settings.tone,
            "products": ProductSerializer(products, many=True).data,
        }
    )
