from rest_framework import serializers

from apps.catalog.models import Product


class ChatRequestSerializer(serializers.Serializer):
    widget_key = serializers.UUIDField()
    customer_key = serializers.CharField(max_length=100)
    message = serializers.CharField(max_length=2000)


class ChatResponseSerializer(serializers.Serializer):
    answer = serializers.CharField()
    confident = serializers.BooleanField()
    order_created = serializers.BooleanField()


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price", "stock", "variants", "description"]
