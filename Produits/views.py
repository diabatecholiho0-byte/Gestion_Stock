from django.shortcuts import render
from . models import *
from django.views.generic import ListView

# # Création de la fonction home.
# def home(request):
#   # Recuperation des donnees.
#   donnees = Produits.objects.all()
#   context = {'donnees':donnees}
#   return render(request,'home.html', context)

# Création d'une vue generique.
class Affichage(ListView):
  template_name = 'home.html'
  queryset = Produits.objects.all()