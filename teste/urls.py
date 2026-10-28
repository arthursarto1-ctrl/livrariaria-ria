from django.urls import path
from . import views

app_name = 'livraria'

urlpatterns = [
    path('', views.lista_livros, name='lista'),
    path('comprar/<slug:slug>/', views.comprar_livros, name='comprar'),
]
