from django.contrib import admin
from .models import Absence, Retard, Sanction

@admin.register(Absence)
class AbsenceAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'matiere', 'date_absence', 'justifiee', 'enregistree_par')
    list_filter = ('justifiee', 'date_absence', 'matiere')
    search_fields = ('eleve__user__username', 'eleve__user__last_name')

@admin.register(Retard)
class RetardAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'matiere', 'date_retard', 'duree_minutes', 'enregistree_par')
    list_filter = ('date_retard', 'matiere')
    search_fields = ('eleve__user__username', 'eleve__user__last_name')

@admin.register(Sanction)
class SanctionAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'type_sanction', 'date_sanction', 'prononcee_par')
    list_filter = ('type_sanction', 'date_sanction')
    search_fields = ('eleve__user__username', 'eleve__user__last_name')
