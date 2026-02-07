from django.db import models
from django.contrib.auth.models import User

class Pet(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    pet_type = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    location = models.CharField(max_length=200)
    status = models.CharField(max_length=10, choices=[
        ('LOST', 'Lost'),
        ('FOUND', 'Found'),
    ])
    contact_info = models.CharField(max_length=100)
    image = models.ImageField(upload_to='pet_images/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)
