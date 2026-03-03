from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('registro-cliente/', views.registro_cliente, name='registro_cliente'),
    path('registro-vendedor/', views.registro_vendedor, name='registro_vendedor'),
    path('login/', views.iniciar_sesion, name='login'),
    path('ladin_page/', views.ladin_page, name='ladin_page'),
    path('panel_vendedor/' , views.panel_vendedor,name='panel_vendedor'),
    path('logout/', views.cerrar_sesion, name='logout'),
]