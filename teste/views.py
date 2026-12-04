from django.shortcuts import get_object_or_404, render

from .models import Livro

def lista_livros(request):
    livros = Livro.objects.all()
    return render(request, 'livraria/lista_livros.html', {'livros': livros})

def comprar_livros(request, slug):
    livro = get_object_or_404(Livro, slug=slug)
    return render(request, 'livraria/comprar_livro.html', {'livro': livro})
def quem_somos(request):
    return render(request, 'livraria/quem_somos.html')

def politica_devolucao(request):
    return render(request, 'livraria/politica_devolucao.html')
def detalhe_livro(request, slug):
    # Busca o livro pelo slug ou retorna um erro 404 se não existir
    livro = get_object_or_404(Livro, slug=slug)
    return render(request, 'livraria/detalhe_livro.html', {'livro': livro})
def custom_page_not_found_view(request, exception):
    return render(request, '404.html', status=404)