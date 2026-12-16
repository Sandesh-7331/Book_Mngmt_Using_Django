from django.db import models

class Book(models.Model):
    name = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    publisher =models.CharField(max_length=150)
    year = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} by {self.author}"

# Create your models here.
