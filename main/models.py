from django.db import models

# Create your models here.

class Murojaat(models.Model):
    ism = models.CharField(max_length=100) 
    tel = models.CharField(max_length=20)
    yosh = models.PositiveIntegerField(default=18)
    murojaat = models.TextField(default="")

    def __str__(self):
        return self.ism
