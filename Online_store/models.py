from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class Category(models.Model):
    name_choices = (
    ("Clothing", "Clothing"),
    ("Toys", "Toys"),
    ("Children's Books", "Children's Books"),
    ("Children's Shoes", "Children's Shoes"),
    )
    name = models.CharField(max_length=255,choices=name_choices,default="Clothing")
    
    
    def __str__(self):
        return self.name
    
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.FileField()
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.FloatField(default=15.000)

    gender_choices = (
        ('boy', 'Boy'),
        ('girl', 'Girl'),
    )
    gender = models.CharField(max_length=10, choices=gender_choices)

    stock = models.PositiveIntegerField()


    def __str__(self):
        return self.name
    
    
class Customer(models.Model):
    name = models.CharField(max_length=255)
    
    
class AgeGroup(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(null=True,blank=True)
    age_choices = (
    ("0_6", "0-6 oy"),
    ("6_12", "6-12 oy"),
    ("1_3", "1-3 yosh"),
    ("3_7", "3-7 yosh")
)
    age = models.CharField(max_length=29,choices=age_choices)
    
    def __str__(self):
        return self.title
    
    
    
class Order(models.Model):
    