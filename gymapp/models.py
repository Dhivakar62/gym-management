from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=30)
    status=models.CharField(max_length=10,default='0')
    
    def __str__(self):
        return self.name
class Package(models.Model):
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    title=models.CharField(max_length=50)
    type = models.CharField(max_length=50)
    duration = models.CharField(max_length=100)
    price = models.CharField(max_length=50)
    description = models.TextField()
    photo = models.ImageField(upload_to='packages/', null=True, blank=True)
    create_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    package = models.ForeignKey(Package, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)
    admin_approved = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.user.username} booked {self.package.title}'

class Payment(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE,related_name='payment_records')
    payment_type = models.CharField(max_length=50)
    payment_status = models.CharField(max_length=50)
    amount_paid=models.CharField(max_length=50)
    is_paid = models.BooleanField(default=False)  # <-- New
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.booking} - {self.payment_type}'

