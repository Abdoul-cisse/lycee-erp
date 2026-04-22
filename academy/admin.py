from django.contrib import admin
from .models import Classe, Matiere, AttributionProfesseur, InscriptionEleve, EmploiDuTemps, Note, Bulletin

@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ('nom', 'niveau', 'annee_scolaire', 'professeur_principal')
    search_fields = ('nom', 'niveau')

@admin.register(Matiere)
class MatiereAdmin(admin.ModelAdmin):
    list_display = ('nom', 'coefficient')
    search_fields = ('nom',)

@admin.register(AttributionProfesseur)
class AttributionProfesseurAdmin(admin.ModelAdmin):
    list_display = ('professeur', 'classe', 'matiere')
    list_filter = ('classe', 'matiere')

@admin.register(InscriptionEleve)
class InscriptionEleveAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'classe')
    list_filter = ('classe',)

@admin.register(EmploiDuTemps)
class EmploiDuTempsAdmin(admin.ModelAdmin):
    list_display = ('classe', 'matiere', 'professeur', 'jour', 'heure_debut', 'heure_fin')
    list_filter = ('jour', 'classe')

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'matiere', 'type_evaluation', 'valeur', 'trimestre', 'date_saisie')
    list_filter = ('trimestre', 'type_evaluation', 'matiere')
    search_fields = ('eleve__user__username', 'eleve__user__last_name')

@admin.register(Bulletin)
class BulletinAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'classe', 'trimestre', 'moyenne_generale')
    list_filter = ('trimestre', 'classe')
