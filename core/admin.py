from django.contrib import admin
from .models import Denuncia

@admin.register(Denuncia)
class DenunciaAdmin(admin.ModelAdmin):
    list_display = ('empresa', 'data_ocorrencia', 'status', 'criado_em')
    search_fields = ('empresa', 'descricao', 'nome_denunciante', 'email_denunciante')
    list_filter = ('status', 'data_ocorrencia')
