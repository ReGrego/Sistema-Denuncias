from django.shortcuts import render, redirect, get_object_or_404
from .models import Denuncia
from .forms import DenunciaForm

def denuncia_new(request):
    if request.method == "POST":
        form = DenunciaForm(request.POST)
        if form.is_valid():
            denuncia = form.save(commit=False)

            # Se marcada como anônima, limpa os dados
            if denuncia.anonima:
                denuncia.nome_denunciante = None
                denuncia.email_denunciante = None

            denuncia.save()
            return redirect('core:denuncia_sucesso', token=denuncia.token)
    else:
        form = DenunciaForm()

    return render(request, 'core/denuncia_form.html', {'form': form})


def denuncia_sucesso(request, token):
    return render(request, 'core/denuncia_sucesso.html', {'token': token})


def consultar_token(request):
    if request.method == 'POST':
        token = request.POST.get('token')
        return redirect('core:ver_denuncia', token=token)

    return render(request, 'core/consulta_token.html')


def ver_denuncia(request, token):
    denuncia = get_object_or_404(Denuncia, token=token)
    return render(request, 'core/ver_denuncia.html', {'denuncia': denuncia})
