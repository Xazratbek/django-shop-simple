from django.contrib import admin
from .models import Category, Product, ProductImages

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name","slug"]
    list_filter = ['name']

class ProductImagesInline(admin.TabularInline):
    model = ProductImages

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["id","name","category","price","available"]
    list_filter = ["name","category","available"]
    list_editable = ["price","available"]
    inlines = [ProductImagesInline]
