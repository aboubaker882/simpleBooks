from django.contrib import admin
from .models import Book, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['name', 'author', 'price', 'stock', 'category']
    list_filter = ['category']
    search_fields = ['name', 'author', 'isbn']
    list_editable = ['price', 'stock']
