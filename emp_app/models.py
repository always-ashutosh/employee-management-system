from django.db import models

# Create your models here.
from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=50)
    role = models.CharField(max_length=50)
    salary = models.IntegerField()
    hire_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.first_name + " " + self.last_name