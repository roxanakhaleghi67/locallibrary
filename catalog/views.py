"""Views for the catalogue: a home page, book list/detail and author list/detail."""

from django.shortcuts import render
from django.views import generic

from .models import Author, Book, BookInstance, Genre


def index(request):
    """Home page with a few catalogue counts."""
    context = {
        "num_books": Book.objects.count(),
        "num_instances": BookInstance.objects.count(),
        "num_instances_available": BookInstance.objects.filter(status__exact="a").count(),
        "num_authors": Author.objects.count(),
        "num_genres": Genre.objects.count(),
    }
    return render(request, "catalog/index.html", context)


class BookListView(generic.ListView):
    """Paginated list of all books."""

    model = Book
    paginate_by = 10
    context_object_name = "book_list"


class BookDetailView(generic.DetailView):
    """Detail page for a single book."""

    model = Book


class AuthorListView(generic.ListView):
    """Paginated list of all authors."""

    model = Author
    paginate_by = 10
    context_object_name = "author_list"


class AuthorDetailView(generic.DetailView):
    """Detail page for a single author."""

    model = Author
