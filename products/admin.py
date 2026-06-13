from django.contrib import admin
from .models import Product, Review


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    search_fields = ['name']
    list_filter = ['category']


admin.site.register(Review)