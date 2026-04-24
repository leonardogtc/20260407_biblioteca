import uuid
from django.db import models


class Autor(models.Model):
    nome = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Autores"

    def __str__(self):
        return self.nome


class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autores = models.ManyToManyField(Autor)
    isbn = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.titulo


class Exemplar(models.Model):
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    identificador_unico = models.UUIDField(
        default=uuid.uuid4, editable=False, unique=True)
    preco_locacao = models.DecimalField(max_digits=6, decimal_places=2)

    class Meta:
        verbose_name_plural = "Exemplares"

    def __str__(self):
        return f"{self.livro.titulo} - {str(self.identificador_unico)[:8]}"
