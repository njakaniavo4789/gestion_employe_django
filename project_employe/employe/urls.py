from django.urls import path
from . import views

urlpatterns = [
    path('liste/', views.liste_employe, name='liste_employe'),
    path('ajouter/', views.ajouter_employe, name='ajouter_employe'), 
    path('modifier/<int:pk>/', views.modifier_employe, name='modifier_employe'),
    path('supprimer/<int:pk>/', views.supprimer_employe, name='supprimer_employe')
]