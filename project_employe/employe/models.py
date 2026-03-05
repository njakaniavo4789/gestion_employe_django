from django.db import models

class Employe(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    salaire = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nom