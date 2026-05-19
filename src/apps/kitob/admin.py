from django.contrib import admin
from apps.kitob.models import Category, Author, Book

# Register your models here.

admin.site.register(Category)
admin.site.register(Author)
admin.site.register(Book)
