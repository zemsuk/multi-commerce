from rest_framework import serializers

from catalog.models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "tenant",
            "name",
            "sku",
            "description",
            "price",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["id", "created_at", "tenant"]
