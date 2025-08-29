from django.db import models

# Create your models here.
class signup(models.Model):
    email = models.EmailField()
    user = models.CharField(max_length=50)
    password = models.CharField(max_length=16)

class contactus(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    message = models.TextField()
