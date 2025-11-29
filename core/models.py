from django.db import models
from django.utils import timezone
import uuid

class Denuncia(models.Model):
    anonima = models.BooleanField(default=True)

    nome = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    empresa = models.CharField(max_length=150)
    descricao = models.TextField()
    data_ocorrencia = models.DateField(default=timezone.now)

    criado_em = models.DateTimeField(auto_now_add=True)
    token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('analise', 'Em Análise'),
        ('concluido', 'Concluído'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')

    def __str__(self):
        return f"{self.empresa} - {self.data_ocorrencia}"
