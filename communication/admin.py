from django.contrib import admin
from .models import MessageClasse, NotificationParent

@admin.register(MessageClasse)
class MessageClasseAdmin(admin.ModelAdmin):
    list_display = ('expediteur', 'classe', 'date_envoi')
    list_filter = ('classe', 'date_envoi')
    search_fields = ('expediteur__username', 'expediteur__last_name', 'contenu')

@admin.register(NotificationParent)
class NotificationParentAdmin(admin.ModelAdmin):
    list_display = ('parent', 'type_notification', 'titre', 'date_creation', 'lue')
    list_filter = ('type_notification', 'lue', 'date_creation')
    search_fields = ('parent__user__username', 'titre')
