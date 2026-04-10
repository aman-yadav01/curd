from django.db import models

# Create your models here.
class ram(models.Model):
    name=models.CharField(max_length=90)
    fathername=models.CharField(max_length=90)
    def __str__(self):
        return self.name +self.fathername
