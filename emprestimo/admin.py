from django.contrib import admin
from .models import Locacao

'''
Aqui vamos expor as @properties que criamos. O Django Admin não permite
editar propriedades calculadas (já que elas não existem no banco), mas
permite listá-las.
'''


@admin.register(Locacao)
class LocacaoAdmin(admin.ModelAdmin):
    # Note que incluímos as @properties aqui:
    list_display = (
        'cliente', 'exemplar', 'data_locacao',
        'data_devolucao_prevista', 'esta_atrasado', 'dias_atraso'
    )

    # Adicionamos filtros laterais para facilitar a gestão
    list_filter = ('estado_na_entrega',)

    # Campos de leitura (essencial para mostrar @properties no
    # formulário de edição)
    readonly_fields = ('data_devolucao_prevista',
                       'esta_atrasado', 'dias_atraso')

    # Organização do formulário
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('cliente', 'exemplar')
        }),
        ('Datas e Prazos', {
            'fields': (
                'prazo_em_dias', 'data_devolucao_real',
                'data_devolucao_prevista')
        }),
        ('Status Financeiro e Conservação', {
            'fields': ('valor_pago', 'multa_atraso', 'esta_atrasado',
                       'dias_atraso', 'estado_na_entrega')
        }),
    )
