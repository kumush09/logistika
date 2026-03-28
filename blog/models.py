from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Service (models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    img = models.ImageField(upload_to='services')
    def __str__(self):
        return self.title

class Contact(models.Model):
    name=models.CharField(max_length=3000)
    email=models.EmailField(max_length=900)
    subject=models.CharField(max_length=9000)
    massage=models.CharField(max_length=9000)
    def __str__(self):
        return self.name

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    def __str__(self):
        return self.user.username
