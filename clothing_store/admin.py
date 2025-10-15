from django.contrib import admin
from .models import ClothType, ClothSize, ClothingItem

@admin.register(ClothType)
class ClothTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(ClothSize)
class ClothSizeAdmin(admin.ModelAdmin):
    list_display = ['size_label', 'description']
    search_fields = ['size_label']

@admin.register(ClothingItem)
class ClothingItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'cloth_type', 'cloth_size', 'price', 'available']
    list_filter = ['cloth_type', 'cloth_size', 'available']
    search_fields = ['name']


