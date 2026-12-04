from django.contrib import admin
from .models import Livro

@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'valor', 'estilo_capa')
    search_fields = ('titulo', 'autor')
    prepopulated_fields = {'slug': ('titulo',)}