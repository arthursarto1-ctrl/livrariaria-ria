from django.db import models
from django.urls import reverse

class Livro(models.Model):
    class EstiloCapa(models.TextChoices):
        AZUL = 'azul', 'Azul'
        VERDE = 'verde', 'Verde'
        ROXO = 'roxo', 'Roxo'
    
    titulo = models.CharField('titulo', max_length=150)
    autor = models.CharField('autor', max_length=120)
    slug = models.SlugField(unique=True)
    desc = models.TextField('descrição')
    valor = models.DecimalField('preço', max_digits=8, decimal_places=2)
    imagem = models.URLField(
        'URL da Imagem da capa',
        max_length=500,
        blank=True,
        help_text=(
            'Informe a URL da imagem, se deixar em branco usará a capa ilustrada'
        ),
    )
    estilo_capa = models.CharField(
        'Estilo da capa',
        max_length=12,
        choices=EstiloCapa.choices,
        default=EstiloCapa.ROXO,
    )
    class Meta:
        ordering = ['titulo']
        verbose_name = 'livro'
        verbose_name_plural = 'livros'
    
    def __str__(self):
        return self.titulo
    
    def get_absolute_url(self):
        return reverse('catalogo:comprar', args=[self.slug])