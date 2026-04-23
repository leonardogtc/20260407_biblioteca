from django.db import models
from django.utils import timezone
from datetime import date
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

    # --- LÓGICA DE NEGÓCIOS ---
    @property
    def data_devolucao_prevista(self):
        '''Calcula a data de devolução prevista com base na data de locação
           e no prazo em dias.'''
        from datetime import timedelta
        return self.data_locacao + timedelta(days=self.prazo_em_dias)

    @property
    def esta_atrasado(self):
        '''Verifica se a locação está atrasada.'''
        if self.data_devolucao_real:
            return self.data_devolucao_real > self.data_devolucao_prevista

        return date.today() > self.data_devolucao_prevista

    @property
    def dias_atraso(self):
        '''Calcula o número de dias de atraso.'''
        if self.esta_atrasado:
            fim = self.data_devolucao_real or date.today()
            atraso = fim - self.data_devolucao_prevista
            return atraso.days
        return 0

    def calcular_multa(self, taxa_diaria=2.00):
        '''Calcula a multa com base no número de dias de
           atraso e na taxa diária.'''
        return self.dias_atraso * taxa_diaria

    def __str__(self):
        return f"{self.cliente.nome} - {self.exemplar.livro.titulo}"


# Create your models here.
