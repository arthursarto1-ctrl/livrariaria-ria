from decimal import Decimal

from django.db import migrations


def seed_livros(apps, schema_editor):
    Livro = apps.get_model('teste', 'Livro')
    livros = [
        ('L', 'Luiz Inacio Lula da Silva', 'l', 'faz o L', '131313.00', ''),
        ('Abelha', 'Abelha Rainha', 'abelha', 'bzzzzzzz', '12345.67', ''),
        ('Batata', 'Pedra', 'batata', 'arroz', '3000.00', ''),
        ('Rabadon', 'Veigar', 'rabadon', 'EU SOU MAL PAREM DE RIR', '3600.00', ''),
        ('Sorvete', 'Eu', 'sorvete', 'Descricao do livro', '0.01', ''),
        ('Veigar', 'Lol', 'veigar', 'Um livro sobre o personagem Veigar', '999999.99', ''),
    ]

    for titulo, autor, slug, desc, valor, imagem in livros:
        Livro.objects.get_or_create(
            slug=slug,
            defaults={
                'titulo': titulo,
                'autor': autor,
                'desc': desc,
                'valor': Decimal(valor),
                'imagem': imagem,
                'estilo_capa': 'roxo',
            },
        )


def remove_seed(apps, schema_editor):
    Livro = apps.get_model('teste', 'Livro')
    Livro.objects.filter(
        slug__in=['l', 'abelha', 'batata', 'rabadon', 'sorvete', 'veigar']
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('teste', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_livros, remove_seed),
    ]
