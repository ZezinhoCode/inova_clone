from django.db import models
from image.models import Image
# Create your models here.

class Client(models.Model):
    imageId = models.ForeignKey(Image, on_delete=models.CASCADE, default=None, null=True, blank=True)
    image = models.CharField(max_length=250)