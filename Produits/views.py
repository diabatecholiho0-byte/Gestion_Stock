from django.shortcuts import render

# Création de la fonction home.
def home(request):
  return render(request,'home.html')
