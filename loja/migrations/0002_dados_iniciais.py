from datetime import date
from decimal import Decimal

from django.db import migrations


def criar_dados_iniciais(apps, schema_editor):
    Categoria = apps.get_model('loja', 'Categoria')
    Vendedor = apps.get_model('loja', 'Vendedor')
    Artigo = apps.get_model('loja', 'Artigo')

    vendedores = {
        'Ana Martins': Vendedor.objects.create(
            nome='Ana Martins',
            descricao='Especialista em tecnologia para casa e trabalho remoto.',
            data_de_criacao=date(2025, 2, 18),
        ),
        'Bruno Rocha': Vendedor.objects.create(
            nome='Bruno Rocha',
            descricao='Seleciona pecas de moda confortaveis e duradouras.',
            data_de_criacao=date(2024, 11, 4),
        ),
        'Clara Nunes': Vendedor.objects.create(
            nome='Clara Nunes',
            descricao='Curadora de artigos para casa, cozinha e decoracao.',
            data_de_criacao=date(2025, 6, 12),
        ),
    }

    categorias = {
        'Tecnologia': Categoria.objects.create(
            nome='Tecnologia',
            descricao='Equipamentos e acessorios uteis para produtividade, estudo e lazer.',
        ),
        'Moda': Categoria.objects.create(
            nome='Moda',
            descricao='Roupa, calcado e acessorios para o dia a dia.',
        ),
        'Casa': Categoria.objects.create(
            nome='Casa',
            descricao='Produtos praticos para organizar, decorar e tornar a casa mais confortavel.',
        ),
    }

    artigos = [
        ('Teclado mecanico compacto', '74.90', 'Teclado com iluminacao branca e switches silenciosos.', date(2026, 1, 9), 'Ana Martins', 'Tecnologia'),
        ('Casaco impermeavel leve', '59.00', 'Casaco respiravel para dias de chuva e deslocacoes urbanas.', date(2026, 1, 11), 'Bruno Rocha', 'Moda'),
        ('Candeeiro de mesa em madeira', '34.90', 'Candeeiro compacto com luz quente para leitura.', date(2026, 1, 14), 'Clara Nunes', 'Casa'),
    ]

    for nome, preco, descricao, data_de_criacao, vendedor, categoria in artigos:
        Artigo.objects.create(
            nome=nome,
            preco=Decimal(preco),
            descricao=descricao,
            data_de_criacao=data_de_criacao,
            vendedor=vendedores[vendedor],
            categoria=categorias[categoria],
        )


def remover_dados_iniciais(apps, schema_editor):
    Categoria = apps.get_model('loja', 'Categoria')
    Vendedor = apps.get_model('loja', 'Vendedor')

    Categoria.objects.filter(nome__in=['Tecnologia', 'Moda', 'Casa']).delete()
    Vendedor.objects.filter(nome__in=['Ana Martins', 'Bruno Rocha', 'Clara Nunes']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(criar_dados_iniciais, remover_dados_iniciais),
    ]
