from django.contrib import admin
from .models import Book

# Basic registration
# admin.site.register(Book)

# Custom admin with extra features
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published_date", "price")
    search_fields = ("title", "author")
    list_filter = ("published_date",)

admin.site.register(Book, BookAdmin)

