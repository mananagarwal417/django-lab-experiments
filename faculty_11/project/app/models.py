from django.db import models

# Create your models here.
class Faculty(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    branch=models.CharField(max_length=100)
    title=models.CharField(max_length=100)

    def __str__(self):
        return self.name