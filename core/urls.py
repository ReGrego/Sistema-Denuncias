from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('nova/', views.denuncia_new, name='denuncia_new'),
    path('sucesso/<uuid:token>/', views.denuncia_sucesso, name='denuncia_sucesso'),
    path('consultar/', views.consultar_token, name='consulta_token'),
    path('<uuid:token>/', views.ver_denuncia, name='ver_denuncia'),
]
