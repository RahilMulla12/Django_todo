from django.utils import timezone 
from django.db import models
from django.contrib.auth.models import User

class TOODO(models.Model):
    srno= models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    date = models.DateField(default=timezone.now)   
    user= models.ForeignKey(User, on_delete=models.CASCADE, )