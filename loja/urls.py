from django.urls import path

from . import views

app_name = 'loja'

urlpatterns = [
    path('', views.lista_artigos, name='lista_artigos'),
    path('categorias/<int:categoria_id>/', views.artigos_por_categoria, name='artigos_por_categoria'),
    path('vendedores/<int:vendedor_id>/', views.perfil_vendedor, name='perfil_vendedor'),
]
