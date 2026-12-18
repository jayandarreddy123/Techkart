from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    description = models.TextField()
    category = models.CharField(max_length=100, default='General')
    image = models.URLField(default="https://picsum.photos/300")
class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    rating = models.IntegerField(default=5)
    comment = models.TextField()
    def __str__(self):
        return f"{self.product.name} - {self.rating}⭐"

    def __str__(self):
        return self.name