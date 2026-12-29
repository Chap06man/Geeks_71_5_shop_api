from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.name}'

class Product(models.Model):
    title = models.CharField(max_length=255)
    descriptions = models.TextField(null=True,blank=True)
    price = models.FloatField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products')

    def __str__(self):
        return f'{self.title} - {self.category}'

class Rewiew(models.Model):
    text = models.TextField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='reviews')
    stars = models.FloatField(default=1.0,validators=[MinValueValidator(1.0),
                                                      MaxValueValidator(5.0)])

    def __str__(self):
        return f'{self.product}'