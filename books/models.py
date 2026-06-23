from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator, MaxLengthValidator


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        validators=[MinLengthValidator(2)]
    )

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(
        max_length=200,
        validators=[MinLengthValidator(10), MaxLengthValidator(50)]
    )
    desc = models.TextField(blank=True, default="")
    rate = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    views = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="books", default=1)
    categories = models.ManyToManyField(Category, related_name="books")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class ISBN(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name="isbn")
    author_title = models.CharField(max_length=200)
    book_title = models.CharField(max_length=200)
    isbn_number = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return f"{self.book_title} ({self.isbn_number})"

