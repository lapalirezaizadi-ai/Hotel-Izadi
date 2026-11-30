from django.contrib import admin
from .models import Contact, Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'room_type', 'capacity', 'price', 'stock', 'is_available', 'created_at')
    list_filter = ('is_available', 'capacity', 'created_at')
    search_fields = ('name', 'room_type', 'description')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'message')
