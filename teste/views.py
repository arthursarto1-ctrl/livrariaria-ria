from django.shortcuts import get_object_or_404, render

from .models import Livro

def lista_livros(request):
    livros = Livro.objects.all()
    return render(request, 'livraria/lista_livros.html', {'livros': livros})

def comprar_livros(request, slug):
    livro = get_object_or_404(Livro, slug=slug)
    return render(request, 'livraria/comprar_livro.html', {'livro': livro})