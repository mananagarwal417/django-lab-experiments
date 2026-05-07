from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    id = models.CharField(max_length=20, primary_key=True)
    phone=models.CharField(max_length=15)
    salary=models.DecimalField(max_digits=10, decimal_places=2)
    job_title=models.CharField(max_length=50)

    def __str__(self):
        return self.name