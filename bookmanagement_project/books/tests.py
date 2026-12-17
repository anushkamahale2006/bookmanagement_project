from django.test import TestCase
from django.urls import reverse
from .models import Book
# Create your tests here.

class BookModelTest(TestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title='Test Book',
            author='Test Author',
            published_year=2023,
            pages=100,
            language='English',
            price='25.50',
        )

    def test_book_list_view(self):
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)
        for field in ('title', 'author', 'published_year', 'pages', 'language', 'price'):
            self.assertContains(response, getattr(self.book, field))