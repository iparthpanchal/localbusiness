from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(signup)
class displaysignup(admin.ModelAdmin):
    list_display = ['email', 'user', 'password']

@admin.register(contactus)
class Displaycontact(admin.ModelAdmin):
    list_display = ["name", "email", "message"]

