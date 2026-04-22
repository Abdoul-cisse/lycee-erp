from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    class RoleChoices(models.TextChoices):
        PROVISEUR = 'PROVISEUR', 'Proviseur'
        CENSEUR = 'CENSEUR', 'Censeur'
        SURVEILLANT = 'SURVEILLANT', 'Surveillant'
        PROFESSEUR = 'PROFESSEUR', 'Professeur'
        ELEVE = 'ELEVE', 'Élève'
        PARENT = 'PARENT', 'Parent'

    role = models.CharField(max_length=20, choices=RoleChoices.choices, default=RoleChoices.ELEVE)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"

class EleveProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='eleve_profile')
    matricule = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Élève: {self.user.first_name} {self.user.last_name}"

class ProfesseurProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='prof_profile')
    speciality = models.CharField(max_length=100)
    
    def __str__(self):
        return f"Professeur: {self.user.first_name} {self.user.last_name}"

class ParentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='parent_profile')
    address = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"Parent: {self.user.first_name} {self.user.last_name}"
