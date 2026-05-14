from django.contrib import admin

from .models import Artigo, Categoria, Vendedor


@admin.register(Artigo)
class ArtigoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'categoria', 'vendedor', 'data_de_criacao')
    list_filter = ('categoria', 'vendedor')
    search_fields = ('nome', 'descricao')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome', 'descricao')


@admin.register(Vendedor)
class VendedorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'data_de_criacao')
    search_fields = ('nome', 'descricao')
