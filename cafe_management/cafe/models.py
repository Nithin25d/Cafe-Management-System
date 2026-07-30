from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """User Profile model for storing additional user information"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    mobile = models.CharField(max_length=10)
    address = models.TextField()

    def __str__(self):
        return self.user.first_name

    class Meta:
        verbose_name_plural = "User Profiles"


class Food(models.Model):
    """Food Menu model for storing food items"""
    food_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='food_images/')

    def __str__(self):
        return self.food_name

    class Meta:
        verbose_name_plural = "Foods"


class Order(models.Model):
    """Order model for tracking customer orders"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(default=1)
    total = models.DecimalField(max_digits=8, decimal_places=2)
    address = models.TextField()
    mobile = models.CharField(max_length=10)
    payment_method = models.CharField(max_length=30, default="Cash on Delivery")
    status = models.CharField(max_length=30, default="Pending")
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.food_name

    class Meta:
        verbose_name_plural = "Orders"
        ordering = ['-date']


class Coupon(models.Model):
    """Coupon model for managing discount coupons"""
    coupon_code = models.CharField(max_length=30, unique=True)
    discount = models.IntegerField()
    expiry_date = models.DateField()

    def __str__(self):
        return self.coupon_code

    class Meta:
        verbose_name_plural = "Coupons"
