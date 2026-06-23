from django.test import TestCase
from django.contrib.auth.models import User, Permission
from django.core.exceptions import ValidationError
from django.urls import reverse
from books.models import Book, Category, ISBN


class BookstoreTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="password123")
        self.category = Category.objects.create(name="Fiction")

    def test_book_title_validation(self):
        short_book = Book(title="Short", rate=4.0, user=self.user)
        with self.assertRaises(ValidationError):
            short_book.full_clean()

        long_title = "A" * 51
        long_book = Book(title=long_title, rate=4.0, user=self.user)
        with self.assertRaises(ValidationError):
            long_book.full_clean()

        valid_book = Book(title="A Perfectly Valid Title", rate=4.0, user=self.user)
        valid_book.full_clean()

    def test_category_name_validation(self):
        invalid_category = Category(name="A")
        with self.assertRaises(ValidationError):
            invalid_category.full_clean()

        valid_category = Category(name="IT")
        valid_category.full_clean()

    def test_isbn_auto_generation_signal(self):
        book = Book.objects.create(title="My Awesome Python Book", rate=4.5, user=self.user)
        self.assertTrue(hasattr(book, "isbn"))
        self.assertIsNotNone(book.isbn)
        self.assertEqual(book.isbn.book_title, book.title)
        self.assertEqual(book.isbn.author_title, f"Author: {self.user.username}")
        self.assertTrue(book.isbn.isbn_number.startswith("978-"))

    def test_authentication_required_views(self):
        response = self.client.get(reverse("book_create"))
        self.assertRedirects(response, f"/login/?next=/create/")

    def test_permission_required_views(self):
        book = Book.objects.create(title="My Permission Check Book", rate=4.0, user=self.user)
        self.client.login(username="testuser", password="password123")
        
        response = self.client.post(reverse("book_delete", args=[book.id]))
        self.assertEqual(response.status_code, 403)

        delete_perm = Permission.objects.get(codename="delete_book")
        self.user.user_permissions.add(delete_perm)
        self.user = User.objects.get(pk=self.user.pk) # Refresh user permissions cache
        
        response = self.client.post(reverse("book_delete", args=[book.id]))
        self.assertRedirects(response, reverse("book_list"))

