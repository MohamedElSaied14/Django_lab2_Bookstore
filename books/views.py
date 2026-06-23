from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from .models import Book
from .forms import BookForm, SignUpForm


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("book_list")
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect("book_list")
    else:
        form = SignUpForm()
    return render(request, "books/signup.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("book_list")
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                next_url = request.GET.get("next", "book_list")
                return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(request, "books/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("book_list")


def book_list(request):
    books = Book.objects.all()
    return render(request, "books/book_list.html", {"books": books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    book.views += 1
    book.save(update_fields=["views"])
    return render(request, "books/book_detail.html", {"book": book})


@login_required(login_url="login")
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            form.save_m2m()
            messages.success(request, "Book created successfully!")
            return redirect("book_list")
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form, "action": "Create"})


@login_required(login_url="login")
def book_edit(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.user != request.user and not request.user.has_perm("books.change_book"):
        raise PermissionDenied("You do not have permission to edit this book.")
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book updated successfully!")
            return redirect("book_detail", book_id=book_id)
    else:
        form = BookForm(instance=book)
    return render(request, "books/book_form.html", {"form": form, "action": "Edit", "book": book})


@login_required(login_url="login")
@permission_required("books.delete_book", raise_exception=True)
def book_delete(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted successfully!")
        return redirect("book_list")
    return render(request, "books/book_confirm_delete.html", {"book": book})

