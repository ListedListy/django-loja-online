# Loja Online Django

Aplicacao Django simples para uma loja online com artigos, categorias e vendedores.

## Funcionalidades

- Lista de artigos disponiveis.
- Vista individual de artigos por categoria.
- Perfil de vendedor com os seus artigos.
- Dados iniciais criados por migration: 3 categorias e 3 artigos.

## Como correr

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Depois abre `http://127.0.0.1:8000/`.

## Rotas

- `/` - lista de artigos disponiveis.
- `/categorias/<id>/` - artigos de uma categoria.
- `/vendedores/<id>/` - perfil de vendedor.
