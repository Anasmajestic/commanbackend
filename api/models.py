from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone= models.CharField(max_length=15)
    course= models.CharField(max_length=100)
    message= models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
    
class Client(models.Model):
    name = models.CharField(max_length=100)
    phone= models.CharField(max_length=15)
    email = models.EmailField()
    service= models.CharField(max_length=100)
    budget= models.CharField(max_length=100)
    message= models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name