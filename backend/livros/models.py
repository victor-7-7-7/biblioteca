from django.db import models

class Livros(models.Model):
    titulo = models.CharField(max_length=150)
    autor =  models.CharField(max_length=100)
    GENERO_CHOICES = [
    ('FICCAO', 'Ficção'),
    ('TECNICO', 'Técnico'),
    ('DIDATICO', 'Didático'),
]
    ano_publicacao = models.IntegerField()
    genero = models.CharField(max_length=10, choices=GENERO_CHOICES)
    
    def __str__(self):
        return self.titulo