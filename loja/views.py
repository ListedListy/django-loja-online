from django.shortcuts import get_object_or_404, render

from .models import Artigo, Categoria, Vendedor


def lista_artigos(request):
    artigos = Artigo.objects.select_related('categoria', 'vendedor')
    categorias = Categoria.objects.all()
    return render(
        request,
        'loja/lista_artigos.html',
        {'artigos': artigos, 'categorias': categorias},
    )


def artigos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, pk=categoria_id)
    artigos = categoria.artigos.select_related('vendedor')
    categorias = Categoria.objects.all()
    return render(
        request,
        'loja/artigos_por_categoria.html',
        {
            'categoria': categoria,
            'artigos': artigos,
            'categorias': categorias,
        },
    )


def perfil_vendedor(request, vendedor_id):
    vendedor = get_object_or_404(Vendedor, pk=vendedor_id)
    artigos = vendedor.artigos.select_related('categoria')
    categorias = Categoria.objects.all()
    return render(
        request,
        'loja/perfil_vendedor.html',
        {
            'vendedor': vendedor,
            'artigos': artigos,
            'categorias': categorias,
        },
    )
