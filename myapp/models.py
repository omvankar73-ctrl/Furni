from django.db import models
from django.utils import timezone

# Create your models here.
class User(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    password=models.CharField(max_length=20)
    mobile=models.IntegerField()
    address=models.TextField()

    def __str__(self):
        return f"{self.name}"

class Product(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    category=(
        ("chair","chair"),
        ("table","table"),
        ("sofa","sofa"),
        )
    pcategory=models.CharField(max_length=20,choices=category)
    pname=models.CharField(max_length=20)
    pprice=models.IntegerField()
    pdesc=models.TextField()
    pimage=models.ImageField(default="")

    def __str__(self):
        return f"{self.pname}"


class Wishlist(models.Model):
    user =models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    ttime=models.DateTimeField(default=timezone.now)

class Cart(models.Model):
    user =models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    ttime=models.DateTimeField(default=timezone.now)
    quantity=models.IntegerField(default=1)
    price=models.IntegerField()
    payment=models.BooleanField(default=False)