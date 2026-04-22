from django.contrib import admin
from .models import FraisScolarite, EcheancierEleve, Paiement

@admin.register(FraisScolarite)
class FraisScolariteAdmin(admin.ModelAdmin):
    list_display = ('libelle', 'classe', 'montant', 'date_limite')
    list_filter = ('classe',)
    search_fields = ('libelle',)

@admin.register(EcheancierEleve)
class EcheancierEleveAdmin(admin.ModelAdmin):
    list_display = ('eleve', 'frais', 'montant_restant_display', 'is_solde', 'paye')
    list_filter = ('paye', 'frais')
    search_fields = ('eleve__user__username', 'eleve__user__last_name')

    def montant_restant_display(self, obj):
        return obj.montant_restant()
    montant_restant_display.short_description = "Reste à payer"

@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ('echeancier', 'montant', 'mode_paiement', 'statut', 'date_paiement', 'enregistre_par')
    list_filter = ('statut', 'mode_paiement', 'date_paiement')
    search_fields = ('echeancier__eleve__user__username', 'echeancier__eleve__user__last_name', 'reference_transaction')
