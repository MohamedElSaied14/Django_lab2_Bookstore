import random
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Book, ISBN


def generate_isbn_number():
    """Generates a random unique ISBN-13 formatted string."""
    while True:
        group = random.randint(0, 9)
        publisher = random.randint(100, 999)
        title = random.randint(10000, 99999)
        check = random.randint(0, 9)
        isbn = f"978-{group}-{publisher}-{title}-{check}"
        if not ISBN.objects.filter(isbn_number=isbn).exists():
            return isbn


@receiver(post_save, sender=Book)
def create_book_isbn(sender, instance, created, **kwargs):
    """Signal receiver to automatically create and assign an ISBN upon Book creation."""
    if created:
        isbn_val = generate_isbn_number()
        author = f"Author: {instance.user.username}" if instance.user else "Unknown Author"
        ISBN.objects.create(
            book=instance,
            author_title=author,
            book_title=instance.title,
            isbn_number=isbn_val
        )
