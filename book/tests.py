from django.test import TestCase
from .models import BookItemEntity

class BookItemEntityTest(TestCase):
    def test_create_book(self):
        book = BookItemEntity.objects.create(
            title="Test Book",
            author="Author Name",
            published_date="2025-01-01",
            isbn="1234567890",
            description="Test description"
        )
        self.assertEqual(str(book), "Test Book")