from django.db import models
from django.contrib.auth.models import User

class Farmer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    
    def __str__(self):
        return self.name
    
class SmsLog(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE, null=True)
    number = models.CharField(max_length=15)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"SMS to {self.number} at {self.created_at}"
    
    

