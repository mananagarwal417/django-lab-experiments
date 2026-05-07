from django.db import models

# Create your models here.
class Alumini(models.Model):
    name=models.CharField(max_length=100)
    usn=models.CharField(max_length=20)
    graduation_year=models.IntegerField()
    company=models.CharField(max_length=30)

    def __str__(self):
        return self.name