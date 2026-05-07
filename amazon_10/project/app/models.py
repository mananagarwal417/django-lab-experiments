from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    usn=models.CharField(max_length=20)
    company=models.CharField(max_length=100)

    def __str__(self):
        return self.name