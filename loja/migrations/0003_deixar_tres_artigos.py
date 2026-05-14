from django.db import migrations


ARTIGOS_A_MANTER = [
    'Teclado mecanico compacto',
    'Casaco impermeavel leve',
    'Candeeiro de mesa em madeira',
]


def deixar_tres_artigos(apps, schema_editor):
    Artigo = apps.get_model('loja', 'Artigo')
    Artigo.objects.exclude(nome__in=ARTIGOS_A_MANTER).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0002_dados_iniciais'),
    ]

    operations = [
        migrations.RunPython(deixar_tres_artigos, migrations.RunPython.noop),
    ]
