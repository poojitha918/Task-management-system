from django.db import models

# Create your models here.
class taskmodel(models.Model):
    name=models.CharField(max_length=60)
    desc=models.TextField()
    deadline=models.DateTimeField()
    
class Historytaskmodel(models.Model):
    name=models.CharField(max_length=60)
    desc=models.TextField()
    deadline=models.DateTimeField()
    

