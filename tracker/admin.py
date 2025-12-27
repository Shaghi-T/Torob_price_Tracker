from django.contrib import admin
from django.contrib.admin import register
from .models import Product, Price, PriceAlert

@register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@register(Price)
class PriceAdmin(admin.ModelAdmin):
    list_display = ['product', 'shop_name', 'price', 'checked_at']
    list_filter = ['shop_name', 'checked_at']

@register(PriceAlert)
class PriceAlertAdmin(admin.ModelAdmin):
    list_display = ['product', 'target_price', 'email', 'is_active']
    list_filter = ['is_active']