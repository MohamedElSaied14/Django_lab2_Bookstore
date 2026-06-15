from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "rate", "views", "created_at")
    list_filter = ("rate",)
    search_fields = ("title", "desc")
    readonly_fields = ("views", "created_at", "updated_at")
    fieldsets = (
        ("Book Info", {
            "fields": ("title", "desc", "rate")
        }),
        ("Stats (Read Only)", {
            "fields": ("views", "created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
