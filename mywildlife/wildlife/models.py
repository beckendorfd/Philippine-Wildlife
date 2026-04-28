from django.db import models

# Create your models here.

class Tane(models.Model):
    common=models.CharField(max_length=30)
    kingdom=models.CharField(max_length=10)
    phylum=models.CharField(max_length=10)
    kaikyuu=models.CharField(max_length=20)
    order=models.CharField(max_length=20)
    family=models.CharField(max_length=20)
    genus=models.CharField(max_length=20)
    species=models.CharField(max_length=20)
    iucn=models.CharField(null=True, blank=True, max_length=25)

    def __str__(self):
        return f"{self.common}"