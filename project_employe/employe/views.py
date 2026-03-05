from django.shortcuts import render
from .models import Employe  # bien respecter la majuscule si ton modèle s'appelle Employe

def liste_employe(request):
    # récupérer tous les employés
    employes = Employe.objects.all()
    # envoyer la liste au template
    return render(request, 'employe/list.html', {'employes': employes})