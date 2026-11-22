from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'contact'
        verbose_name = 'تماس'
        verbose_name_plural = 'پیام‌های تماس'

    def __str__(self):
        return f"{self.name} - {self.email}"

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.PositiveIntegerField(default=0)
    stock = models.PositiveIntegerField(default=1)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'product'
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'

    def __str__(self):
        return self.name

class Room(models.Model):
    name = models.CharField(max_length=150)
    room_type = models.CharField(max_length=100, blank=True)
    price = models.PositiveIntegerField(default=0)
    capacity = models.PositiveIntegerField(default=2)
    image = models.CharField(max_length=255, default='images/room_traditional.jpg')
    description = models.TextField(blank=True)
    features = models.CharField(max_length=255, blank=True, default='تهویه هوشمند، اینترنت پرسرعت، صبحانه رایگان')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'room'
        verbose_name = 'اتاق'
        verbose_name_plural = 'اتاق‌ها'

    def __str__(self):
        return f"{self.name} - {self.price} تومان"
