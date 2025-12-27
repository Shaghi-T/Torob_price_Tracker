from rest_framework import serializers
from .models import Product, Price, PriceAlert


class PriceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Price
        fields = ['id', 'shop_name', 'price', 'checked_at']


class ProductSerializer(serializers.ModelSerializer):
    prices = PriceSerializer(many=True, read_only=True)
    cheapest_price = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'torob_url', 'image_url', 'created_at', 'prices', 'cheapest_price']
    
    def get_cheapest_price(self, obj):
        cheapest = obj.prices.order_by('price').first()
        if cheapest:
            return cheapest.price
        return None


class PriceAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceAlert
        fields = ['id', 'product', 'target_price', 'email', 'is_active', 'created_at']