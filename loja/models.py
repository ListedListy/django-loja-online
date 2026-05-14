from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField()

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Vendedor(models.Model):
    nome = models.CharField(max_length=120)
    descricao = models.TextField()
    data_de_criacao = models.DateField(verbose_name='data de inscricao')

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Artigo(models.Model):
    nome = models.CharField(max_length=150)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    descricao = models.TextField()
    data_de_criacao = models.DateField(verbose_name='data de publicacao')
    vendedor = models.ForeignKey(
        Vendedor,
        on_delete=models.CASCADE,
        related_name='artigos',
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='artigos',
    )

    class Meta:
        ordering = ['-data_de_criacao', 'nome']

    def __str__(self):
        return self.nome
