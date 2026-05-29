from django.shortcuts import render, redirect
from .models import Book
from .forms import BookForm


def book_dashboard(request):
    # Requirements: Display all, display price > 100, display total count
    all_books = Book.objects.all()
    expensive_books = Book.objects.filter(price__gt=100)
    total_books = Book.objects.count()

    context = {
        'all_books': all_books,
        'expensive_books': expensive_books,
        'total_books': total_books,
    }
    return render(request, 'books/dashboard.html', context)


def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_dashboard')
    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})