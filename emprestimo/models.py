from django.db import models
from acervo.models import Exemplar
from clientes.models import Cliente


class Locacao(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    exemplar = models.ForeignKey(Exemplar, on_delete=models.PROTECT)

    data_locacao = models.DateTimeField(auto_now_add=True)
    prazo_em_dias = models.PositiveIntegerField(default=7)
    data_devolucao_real = models.DateTimeField(null=True, blank=True)

    valor_pago = models.DecimalField(
        max_digits=6, decimal_places=2, default=0.00)
    multa_atraso = models.DecimalField(
        max_digits=6, decimal_places=2, default=0.00)

    ESTADO_CONSERVACAO = (
        ('perfeito', 'Perfeito'),
        ('danificado', 'Danificado'),
        ('rasurado', 'Rasurado'),
    )
    estado_na_entrega = models.CharField(
        max_length=20, choices=ESTADO_CONSERVACAO, default='perfeito')

    def __str__(self):
        return f"{self.cliente.nome} - {self.exemplar.livro.titulo}"


# Create your models here.
