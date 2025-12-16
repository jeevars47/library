from django.contrib import admin
from apps.models import Book

class BookAdmin(admin.ModelAdmin):
    list_display = ['bno','bname','byear','bprice']

admin.site.register(Book,BookAdmin)