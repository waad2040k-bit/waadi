# commerce/admin.py
from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem, Payment, Shipment


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ("unit_price",)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "is_active", "created_at")
    list_filter = ("is_active", "created_at")
    search_fields = ("user__username", "user__email")
    list_select_related = ("user",)
    inlines = [CartItemInline]


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("id", "cart", "product", "variant", "quantity", "unit_price")
    list_filter = ("quantity",)
    search_fields = ("product__title", "variant__sku")
    list_select_related = ("cart", "product", "variant")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product_title", "sku", "unit_price")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "status", "total", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("id", "user__username", "user__email")
    list_select_related = ("user", "shipping_address")
    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "product_title", "sku", "quantity", "unit_price")
    search_fields = ("product_title", "sku", "order__id")
    list_select_related = ("order", "product", "variant")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "status", "provider", "amount", "transaction_id", "created_at")
    list_filter = ("status", "provider", "created_at")
    search_fields = ("transaction_id", "order__id")
    list_select_related = ("order",)


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "status", "carrier", "tracking_number", "shipped_at", "delivered_at")
    list_filter = ("status", "carrier")
    search_fields = ("tracking_number", "order__id")
    list_select_related = ("order",)
