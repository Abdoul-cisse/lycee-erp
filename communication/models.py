from django.db import models
from accounts.models import CustomUser, ParentProfile
from academy.models import Classe

class MessageClasse(models.Model):
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='messages')
    expediteur = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='messages_envoyes')
    contenu = models.TextField()
    fichier_joint = models.FileField(upload_to='fichiers_chat/', null=True, blank=True)
    date_envoi = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Msg de {self.expediteur} à {self.classe} le {self.date_envoi.strftime('%d/%m/%Y %H:%M')}"

class NotificationParent(models.Model):
    TYPES_NOTIFICATION = [
        ('ABSENCE', 'Absence'),
        ('RETARD', 'Retard'),
        ('SANCTION', 'Sanction'),
        ('FINANCE', 'Rappel de paiement'),
        ('INFO', 'Information Générale'),
    ]
    parent = models.ForeignKey(ParentProfile, on_delete=models.CASCADE, related_name='notifications')
    type_notification = models.CharField(max_length=20, choices=TYPES_NOTIFICATION)
    titre = models.CharField(max_length=150)
    message = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    lue = models.BooleanField(default=False)

    def __str__(self):
        etat = "Lue" if self.lue else "Non lue"
        return f"[{self.get_type_notification_display()}] à {self.parent} - {etat}"
