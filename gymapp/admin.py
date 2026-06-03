from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category, Package, Booking,Payment

admin.site.register(Category)
admin.site.register(Package)
admin.site.register(Booking)
admin.site.register(Payment)


