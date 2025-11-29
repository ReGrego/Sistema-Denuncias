from django import forms
from .models import Denuncia

class DenunciaForm(forms.ModelForm):
    class Meta:
        model = Denuncia
        fields = [
            'anonima',
            'nome',
            'email',
            'empresa',
            'descricao',
            'data_ocorrencia'
        ]
