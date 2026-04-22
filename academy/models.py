from django.db import models
from accounts.models import ProfesseurProfile, EleveProfile

class Classe(models.Model):
    nom = models.CharField(max_length=50, unique=True)
    niveau = models.CharField(max_length=50)
    annee_scolaire = models.CharField(max_length=9)  # ex: 2023-2024
    professeur_principal = models.ForeignKey(ProfesseurProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='classes_principales')
    
    def __str__(self):
        return f"{self.nom} ({self.annee_scolaire})"

class Matiere(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    coefficient = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.nom

class AttributionProfesseur(models.Model):
    professeur = models.ForeignKey(ProfesseurProfile, on_delete=models.CASCADE, related_name='attributions')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='attributions')
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE, related_name='attributions')

    class Meta:
        unique_together = ('professeur', 'classe', 'matiere')

    def __str__(self):
        return f"{self.professeur} - {self.matiere} en {self.classe}"

class InscriptionEleve(models.Model):
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='inscriptions')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='eleves_inscrits')

    class Meta:
        unique_together = ('eleve', 'classe')

    def __str__(self):
        return f"{self.eleve} inscrit en {self.classe}"

class EmploiDuTemps(models.Model):
    JOURS_SEMAINE = [
        ('LUNDI', 'Lundi'),
        ('MARDI', 'Mardi'),
        ('MERCREDI', 'Mercredi'),
        ('JEUDI', 'Jeudi'),
        ('VENDREDI', 'Vendredi'),
        ('SAMEDI', 'Samedi'),
    ]
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='emplois_du_temps')
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    professeur = models.ForeignKey(ProfesseurProfile, on_delete=models.CASCADE)
    jour = models.CharField(max_length=10, choices=JOURS_SEMAINE)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()

    def __str__(self):
        return f"{self.classe} - {self.matiere} ({self.jour} {self.heure_debut}-{self.heure_fin})"

class Note(models.Model):
    TYPES_EVALUATION = [
        ('DEVOIR', 'Devoir'),
        ('EXAMEN', 'Examen'),
        ('TD', 'Travaux Dirigés'),
    ]
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='notes')
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    type_evaluation = models.CharField(max_length=10, choices=TYPES_EVALUATION)
    valeur = models.DecimalField(max_digits=4, decimal_places=2)  # ex: 15.50
    date_saisie = models.DateField(auto_now_add=True)
    trimestre = models.PositiveIntegerField(choices=[(1, 'Trimestre 1'), (2, 'Trimestre 2'), (3, 'Trimestre 3')])
    
    def __str__(self):
        return f"{self.eleve} - {self.matiere} : {self.valeur}"

class Bulletin(models.Model):
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='bulletins')
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE)
    trimestre = models.PositiveIntegerField(choices=[(1, 'Trimestre 1'), (2, 'Trimestre 2'), (3, 'Trimestre 3')])
    moyenne_generale = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    appreciation = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('eleve', 'trimestre', 'classe')

    def __str__(self):
        return f"Bulletin {self.eleve} - T{self.trimestre} - {self.classe}"
