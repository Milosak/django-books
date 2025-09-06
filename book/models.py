from django.db import models

class BookItemEntity(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    published_date = models.DateField()
    isbn = models.CharField(max_length=100)
    description = models.CharField(max_length=100)

    def __str__(self):
        return self.title