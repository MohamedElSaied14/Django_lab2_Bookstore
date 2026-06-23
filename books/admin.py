from django.contrib import admin
from .models import Book, Category, ISBN


class ISBNInline(admin.StackedInline):
    model = ISBN
    extra = 0
    can_delete = False
    verbose_name = "ISBN Assignment"
    verbose_name_plural = "ISBN Assignment"


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "rate", "views", "user", "display_categories", "display_isbn", "created_at")
    list_filter = ("categories", "user", "rate")
    search_fields = ("title", "desc")
    readonly_fields = ("views", "created_at", "updated_at")
    inlines = [ISBNInline]
    fieldsets = (
        ("Book Info", {
            "fields": ("title", "desc", "rate", "user", "categories")
        }),
        ("Stats (Read Only)", {
            "fields": ("views", "created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )

    def display_categories(self, obj):
        return ", ".join([c.name for c in obj.categories.all()])
    display_categories.short_description = "Categories"

    def display_isbn(self, obj):
        return obj.isbn.isbn_number if hasattr(obj, "isbn") else "N/A"
    display_isbn.short_description = "ISBN"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(ISBN)
class ISBNAdmin(admin.ModelAdmin):
    list_display = ("isbn_number", "book_title", "author_title", "book")
    search_fields = ("isbn_number", "book_title", "author_title")

