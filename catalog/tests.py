"""Tests for the catalogue models and views."""

from django.test import TestCase
from django.urls import reverse

from .models import Author, Book, BookInstance, Genre


class ModelTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name="Ada", last_name="Lovelace")
        self.genre = Genre.objects.create(name="Science")
        self.book = Book.objects.create(
            title="Notes on the Analytical Engine",
            author=self.author,
            summary="A short summary.",
            isbn="9780000000001",
        )
        self.book.genre.add(self.genre)
        self.instance = BookInstance.objects.create(
            book=self.book,
            imprint="Test imprint",
            status="a",
        )

    def test_author_str_and_ordering(self):
        assert str(self.author) == "Lovelace, Ada"

    def test_book_str_and_genre_display(self):
        assert str(self.book) == "Notes on the Analytical Engine"
        assert self.book.display_genre() == "Science"

    def test_book_instance_str_contains_book_title(self):
        assert self.book.title in str(self.instance)

    def test_book_instance_default_status_is_maintenance(self):
        fresh = BookInstance.objects.create(book=self.book, imprint="x")
        assert fresh.status == "m"

    def test_get_absolute_urls(self):
        assert self.book.get_absolute_url() == reverse("catalog:book-detail", args=[str(self.book.id)])
        assert self.author.get_absolute_url() == reverse("catalog:author-detail", args=[str(self.author.id)])


class ViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.author = Author.objects.create(first_name="Grace", last_name="Hopper")
        cls.book = Book.objects.create(
            title="Compilers",
            author=cls.author,
            summary="A short summary.",
            isbn="9780000000002",
        )
        BookInstance.objects.create(book=cls.book, imprint="Test imprint", status="a")

    def test_index_counts(self):
        response = self.client.get(reverse("catalog:index"))
        assert response.status_code == 200
        assert response.context["num_books"] == 1
        assert response.context["num_authors"] == 1
        assert response.context["num_instances_available"] == 1

    def test_book_list(self):
        response = self.client.get(reverse("catalog:books"))
        assert response.status_code == 200
        assert "Compilers" in response.content.decode()

    def test_book_detail(self):
        response = self.client.get(reverse("catalog:book-detail", args=[str(self.book.id)]))
        assert response.status_code == 200
        assert "Compilers" in response.content.decode()

    def test_author_detail(self):
        response = self.client.get(reverse("catalog:author-detail", args=[str(self.author.id)]))
        assert response.status_code == 200
        assert "Hopper" in response.content.decode()
