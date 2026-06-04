from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255)

class Product(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    inventory = models.PositiveSmallIntegerField()
    Category = models.ForeignKey(Category, on_delete=models.PROTECT)
    
class Order(models.Model):
    PENDING = 'P'
    COMPELETED = 'C'
    FAILD = 'F'
    
    PAYMENT_STATUS = [
        (PENDING, 'Pending'),
        (COMPELETED, 'Completed'),
        (FAILD, 'Failed'),
    ]
    
    placed_at = models.DateTimeField(auto_now_add=True)
    status_payment = models.CharField(
        max_length=1,
        choices=PAYMENT_STATUS,
        default=PENDING
    )
    
    Customer = models.ForeignKey('Customer', on_delete=models.PROTECT)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

class Customer(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, primary_key=True)
    
class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

class CartItems(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()