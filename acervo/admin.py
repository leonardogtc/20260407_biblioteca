from django.contrib import admin
from .models import Autor, Livro, Exemplar

# Register your models here.
admin.site.register(Autor)


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'isbn')
    search_fields = ('titulo', 'isbn')


@admin.register(Exemplar)
class ExemplarAdmin(admin.ModelAdmin):
    list_display = ('livro', 'identificador_unico', 'preco_locacao')
    search_fields = ('livro__titulo', 'identificador_unico')
    list_filter = ('livro',)
