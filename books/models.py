from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    rating = models.PositiveIntegerField()  # assume 1-5 rating
    review = models.TextField()

    def __str__(self):
        return self.title
