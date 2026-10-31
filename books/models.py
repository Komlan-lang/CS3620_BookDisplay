from django.db import models

# Create your models here.
class Book(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    genre = models.CharField(max_length=200, default='favorites')
    image = models.ImageField(upload_to='books/', blank=True, null=True)

    def __str__(self):
        return self.name