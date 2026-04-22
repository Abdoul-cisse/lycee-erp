from django.db import models
from accounts.models import EleveProfile, CustomUser
from academy.models import Classe

class FraisScolarite(models.Model):
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='frais')
    libelle = models.CharField(max_length=100) # ex: Frais d'inscription, Tranche 1, Tenue scolaire
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_limite = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.libelle} - {self.classe} ({self.montant} FCFA)"

class EcheancierEleve(models.Model):
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='echeanciers')
    frais = models.ForeignKey(FraisScolarite, on_delete=models.CASCADE)
    paye = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ('eleve', 'frais')

    def montant_restant(self):
        total_paye = sum(paiement.montant for paiement in self.paiements.all() if paiement.statut == 'VALIDE')
        return max(self.frais.montant - total_paye, 0)

    def is_solde(self):
        return self.montant_restant() <= 0

    def __str__(self):
        return f"Échéance: {self.eleve} - {self.frais.libelle} (Reste: {self.montant_restant()})"

class Paiement(models.Model):
    STATUT_PAIEMENT = [
        ('EN_ATTENTE', 'En Attente'),
        ('VALIDE', 'Validé'),
        ('REJETE', 'Rejeté'),
    ]
    MODES_PAIEMENT = [
        ('ESPECES', 'Espèces'),
        ('VIREMENT', 'Virement Bancaire'),
        ('MOBILE_MONEY', 'Mobile Money'),
        ('CHEQUE', 'Chèque'),
    ]
    echeancier = models.ForeignKey(EcheancierEleve, on_delete=models.CASCADE, related_name='paiements')
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_paiement = models.DateTimeField(auto_now_add=True)
    mode_paiement = models.CharField(max_length=20, choices=MODES_PAIEMENT)
    reference_transaction = models.CharField(max_length=100, blank=True, null=True)
    statut = models.CharField(max_length=20, choices=STATUT_PAIEMENT, default='EN_ATTENTE')
    enregistre_par = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, limit_choices_to={'role__in': ['PROVISEUR', 'PARENT']})

    def __str__(self):
        return f"Paiement de {self.montant} par {self.echeancier.eleve} ({self.get_statut_display()})"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.echeancier.is_solde() and not self.echeancier.paye:
            self.echeancier.paye = True
            self.echeancier.save()
