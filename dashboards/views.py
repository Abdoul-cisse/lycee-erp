from django.shortcuts import render
from accounts.decorators import role_required
from accounts.models import CustomUser, EleveProfile, ProfesseurProfile
from finance.models import Paiement, EcheancierEleve
from discipline.models import Absence, Retard, Sanction
from academy.models import Classe, AttributionProfesseur, InscriptionEleve, Note, Bulletin, EmploiDuTemps
from communication.models import MessageClasse, NotificationParent


# ── PROVISEUR ─────────────────────────────────────────────────────────────────
@role_required('PROVISEUR')
def proviseur_dashboard(request):
    context = {
        'nb_eleves': EleveProfile.objects.count(),
        'nb_profs': ProfesseurProfile.objects.count(),
        'nb_classes': Classe.objects.count(),
        'total_encaisse': sum(p.montant for p in Paiement.objects.filter(statut='VALIDE')),
        'paiements_recents': Paiement.objects.select_related('echeancier__eleve__user').order_by('-date_paiement')[:10],
        'impayés': EcheancierEleve.objects.filter(paye=False).count(),
    }
    return render(request, 'proviseur/dashboard.html', context)


# ── CENSEUR ────────────────────────────────────────────────────────────────────
@role_required('CENSEUR')
def censeur_dashboard(request):
    context = {
        'classes': Classe.objects.all().order_by('niveau', 'nom'),
        'attributions': AttributionProfesseur.objects.select_related('professeur__user', 'classe', 'matiere').all(),
        'emplois': EmploiDuTemps.objects.select_related('classe', 'matiere', 'professeur__user').all(),
    }
    return render(request, 'censeur/dashboard.html', context)


# ── SURVEILLANT ────────────────────────────────────────────────────────────────
@role_required('SURVEILLANT')
def surveillant_dashboard(request):
    from datetime import date
    context = {
        'absences_jour': Absence.objects.filter(date_absence=date.today()).select_related('eleve__user', 'matiere'),
        'retards_jour': Retard.objects.filter(date_retard=date.today()).select_related('eleve__user'),
        'sanctions_recentes': Sanction.objects.select_related('eleve__user').order_by('-date_sanction')[:10],
        'eleves': EleveProfile.objects.select_related('user').all(),
    }
    return render(request, 'surveillant/dashboard.html', context)


# ── PROFESSEUR ─────────────────────────────────────────────────────────────────
@role_required('PROFESSEUR')
def professeur_dashboard(request):
    try:
        prof_profile = request.user.prof_profile
        attributions = AttributionProfesseur.objects.filter(professeur=prof_profile).select_related('classe', 'matiere')
        classes_ids = attributions.values_list('classe_id', flat=True)
        messages_chat = MessageClasse.objects.filter(classe_id__in=classes_ids).select_related('expediteur', 'classe').order_by('-date_envoi')[:20]
    except ProfesseurProfile.DoesNotExist:
        attributions = []
        messages_chat = []
    context = {
        'attributions': attributions,
        'messages_chat': messages_chat,
    }
    return render(request, 'professeur/dashboard.html', context)


# ── ELEVE ──────────────────────────────────────────────────────────────────────
@role_required('ELEVE')
def eleve_dashboard(request):
    try:
        eleve_profile = request.user.eleve_profile
        inscription = InscriptionEleve.objects.filter(eleve=eleve_profile).select_related('classe').first()
        classe = inscription.classe if inscription else None
        notes = Note.objects.filter(eleve=eleve_profile).select_related('matiere').order_by('-date_saisie')
        emploi_du_temps = EmploiDuTemps.objects.filter(classe=classe).select_related('matiere', 'professeur__user') if classe else []
        messages_chat = MessageClasse.objects.filter(classe=classe).select_related('expediteur').order_by('-date_envoi')[:20] if classe else []
    except EleveProfile.DoesNotExist:
        notes, emploi_du_temps, messages_chat, classe = [], [], [], None
    context = {
        'notes': notes,
        'emploi_du_temps': emploi_du_temps,
        'messages_chat': messages_chat,
        'classe': classe,
    }
    return render(request, 'eleve/dashboard.html', context)


# ── PARENT ─────────────────────────────────────────────────────────────────────
@role_required('PARENT')
def parent_dashboard(request):
    try:
        parent_profile = request.user.parent_profile
        notifications = NotificationParent.objects.filter(parent=parent_profile).order_by('-date_creation')
    except Exception:
        notifications = []
    context = {
        'notifications': notifications,
    }
    return render(request, 'parent/dashboard.html', context)
