from django.db import models
from leitores.models import Leitor
from livros.models import Livros

class Emprestimos(models.Model):
    data_emprestimo = models.DateField()
    data_devolucao = models.DateField()
    STATUS_CHOICES = [
    ('EMPRESTADO', 'Emprestado'),
    ('DEVOLVIDO', 'Devolvido'),
]

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='EMPRESTADO')    
    leitor = models.ForeignKey(Leitor, on_delete=models.CASCADE)
    livro = models.ForeignKey(Livros, on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.leitor} - {self.livro}"