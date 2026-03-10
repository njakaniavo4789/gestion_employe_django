from django.shortcuts import render, redirect,get_object_or_404
from .models import Employe 
from django import forms
from .forms import EmployeForm
def liste_employe(request):
    # récupérer tous les employés
    employes = Employe.objects.all()
    # envoyer la liste au template
    return render(request, 'employe/list.html', {'employes': employes})
# CREATE (Ajouter)
def ajouter_employe(request):
    form = EmployeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('liste_employe')
    return render(request, 'employe/form.html', {'form': form})  # <-- form dans le contexte
# Update (modifier)
def modifier_employe(request, pk):
    employe_a_modifier = get_object_or_404(Employe, pk=pk)

    if request.method == 'POST':
        form = EmployeForm(request.POST, instance=employe_a_modifier)
        if form.is_valid():
            form.save()
            return redirect('liste_employe')
    else:
        form = EmployeForm(instance=employe_a_modifier)  

    return render(request, 'employe/form.html', {'form': form})
# DELETE
def supprimer_employe(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    
    if request.method == 'POST':
        employe.delete()
        return redirect('liste_employe')
    
    # Si quelqu'un arrive en GET → on redirige ou on montre une confirmation
    # (mais avec @require_POST, ça renverra 405 Method Not Allowed)
    return redirect('liste_employe')