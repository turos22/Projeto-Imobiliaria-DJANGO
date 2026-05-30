from django.db import models
from django.contrib.auth.models import User
from plataforma.models import Imovei, Cidade, Visitas

class Cadastro(models.Model):
    nome = models.CharField(max_length=50)
    email = models.EmailField()
    idade = models.IntegerField()
    cpf = models.CharField(max_length=14)
    telefone = models.CharField(max_length=15)
    renda_mensal = models.FloatField()
    cidade_nascto = models.ForeignKey(Cidade, on_delete=models.DO_NOTHING)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    imoveis = models.ManyToManyField(Imovei, blank=True)

    def __str__(self) -> str:
        return self.nome