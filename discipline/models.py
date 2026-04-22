from django.db import models
from accounts.models import EleveProfile, CustomUser
from academy.models import Matiere

class Absence(models.Model):
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='absences')
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE, null=True, blank=True)
    date_absence = models.DateField(auto_now_add=True)
    justifiee = models.BooleanField(default=False)
    motif = models.TextField(blank=True, null=True)
    enregistree_par = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, limit_choices_to={'role__in': ['SURVEILLANT', 'PROFESSEUR']})
    
    def __str__(self):
        return f"Absence de {self.eleve} le {self.date_absence}"

class Retard(models.Model):
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='retards')
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE, null=True, blank=True)
    date_retard = models.DateField(auto_now_add=True)
    duree_minutes = models.PositiveIntegerField(help_text="Durée du retard en minutes")
    motif = models.TextField(blank=True, null=True)
    enregistree_par = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, limit_choices_to={'role__in': ['SURVEILLANT', 'PROFESSEUR']})

    def __str__(self):
        return f"Retard de {self.eleve} ({self.duree_minutes} min) le {self.date_retard}"

class Sanction(models.Model):
    TYPES_SANCTION = [
        ('AVERTISSEMENT', 'Avertissement'),
        ('BLAME', 'Blâme'),
        ('RETENUE', 'Heures de retenue'),
        ('EXCLUSION_TEMPORAIRE', 'Exclusion Temporaire'),
        ('EXCLUSION_DEFINITIVE', 'Exclusion Définitive'),
    ]
    eleve = models.ForeignKey(EleveProfile, on_delete=models.CASCADE, related_name='sanctions')
    type_sanction = models.CharField(max_length=25, choices=TYPES_SANCTION)
    motif = models.TextField()
    date_sanction = models.DateField(auto_now_add=True)
    duree_exclusion_jours = models.PositiveIntegerField(null=True, blank=True, help_text="Remplir uniquement si exclusion temporaire")
    prononcee_par = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, limit_choices_to={'role__in': ['SURVEILLANT', 'CENSEUR', 'PROVISEUR']})

    def __str__(self):
        return f"{self.get_type_sanction_display()} pour {self.eleve} le {self.date_sanction}"
