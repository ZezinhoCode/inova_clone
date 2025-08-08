from django.db import models
from image.models import Image
from enum import Enum
# Create your models here.

class Category(Enum):
  ESTRATEGICO = "estratégico"
  PESSOAS = "pessoas"
  PROCESSOS = "processos"
  FINANCEIRO = "financeiro"
  MARKETING_E_VENDAS = "marketing e vendas"
  NAO_CATEGORIZADO = "não categorizado"

class Post(models.Model):
  postId = models.AutoField(primary_key=True)
  title = models.CharField(max_length=250)
  content = models.TextField()
  imageId = models.ForeignKey(Image, on_delete=models.CASCADE, default=None, null=True, blank=True)
  category = models.CharField(
        max_length=50,
        default=Category.NAO_CATEGORIZADO.value
    )
  createdAt = models.DateField(auto_now_add=True) # adiciona automaticamente a data de criação no formato YYYY/MM/DD
  
  def __str__(self):
    return self.title