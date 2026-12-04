from django.urls import path
from . import views

app_name = 'livraria'

urlpatterns = [
    path('', views.lista_livros, name='lista'),
    path('comprar/<slug:slug>/', views.comprar_livros, name='comprar'),
    path('quem-somos/', views.quem_somos, name='quem_somos'),
    path('politica-devolucao/', views.politica_devolucao, name='politica_devolucao'),
    path('livro/<slug:slug>/', views.detalhe_livro, name='detalhe'),
]
handler404 = 'teste.views.custom_page_not_found_view'