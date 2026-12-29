from django.db import models

# Création de la table categorie.
class Categories(models.Model):
  name = models.CharField(max_length=200)
  def __str__(self):
    return self.name

# Création de la table produit.
class Produits(models.Model):
  name = models.CharField(max_length=200)
  category = models.ForeignKey(Categories, on_delete=models.CASCADE)
  price = models.IntegerField()
  quantite = models.PositiveIntegerField(default=0)
  description = models.TextField()
  date_ajout = models.DateTimeField(auto_now_add=True)
  date_expiration = models.DateField()
  image = models.ImageField(null=True, blank=True, upload_to='media/')

  class Meta:
    ordering = ['-date_ajout']

  def statut_quantite(self):
    if self.quantite == 0:
      return 'red'
    elif self.quantite <= 10:
      return 'orange'
    else:
      return 'green'
  def __str__(self):
    return self.name

# Création de la table customer.
class Customer(models.Model):
  name = models.CharField(max_length=200)
  def __str__(self):
    return self.name
  
# Création de la table vente.
class Vente(models.Model):
  produit = models.ForeignKey(Produits,on_delete=models.CASCADE)
  sale_date = models.DateTimeField(auto_now_add=True)
  customer = models.CharField(max_length=200)
  total_amount = models.DecimalField(max_digits=10, decimal_places=2)
  def __str__(self):
    return self.produit

# Création de la table facture.
class Facture_Client(models.Model):
  customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
  quantite = models.PositiveIntegerField()
  date_achat = models.DateTimeField(auto_now_add=False)
  total_amount = models.ForeignKey(Vente, on_delete=models.CASCADE)
  produit = models.ForeignKey(Produits, on_delete=models.CASCADE) 
  def __str__(self):
    return f"le reçu de {self.customer.customer}"
  