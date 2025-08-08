from django.db import models
# Create your models here.

class Image(models.Model):
    id = models.AutoField(primary_key=True)
    url = models.URLField()
    description = models.CharField(max_length=250)