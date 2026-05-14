from django.test import TestCase
from django.urls import reverse

from .models import Artigo, Categoria, Vendedor


class LojaViewsTests(TestCase):
    def test_dados_iniciais_estao_disponiveis(self):
        self.assertEqual(Categoria.objects.count(), 3)
        self.assertEqual(Artigo.objects.count(), 3)
        self.assertEqual(Vendedor.objects.count(), 3)

    def test_lista_artigos(self):
        response = self.client.get(reverse('loja:lista_artigos'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Artigos disponiveis')
        self.assertContains(response, 'Teclado mecanico compacto')

    def test_artigos_por_categoria(self):
        categoria = Categoria.objects.get(nome='Tecnologia')
        response = self.client.get(reverse('loja:artigos_por_categoria', args=[categoria.id]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Tecnologia')
        self.assertContains(response, 'Teclado mecanico compacto')

    def test_perfil_vendedor(self):
        vendedor = Vendedor.objects.get(nome='Ana Martins')
        response = self.client.get(reverse('loja:perfil_vendedor', args=[vendedor.id]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ana Martins')
        self.assertContains(response, 'Teclado mecanico compacto')
