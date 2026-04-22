"""
Script de peuplement (Seeding) pour l'ERP Lycée.
Crée des données réalistes pour tester les dashboards.
"""
import os
import django
import random
from datetime import date, timedelta, datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from accounts.models import CustomUser, EleveProfile, ProfesseurProfile, ParentProfile
from academy.models import Classe, Matiere, AttributionProfesseur, InscriptionEleve, Note, EmploiDuTemps
from discipline.models import Absence, Retard, Sanction
from finance.models import FraisScolarite, EcheancierEleve, Paiement
from communication.models import MessageClasse, NotificationParent

def seed():
    print("--- DEBUT DU PEUPLEMENT ---")

    # 1. Matieres
    maths, _ = Matiere.objects.get_or_create(nom="Mathematiques", coefficient=5)
    fr, _ = Matiere.objects.get_or_create(nom="Francais", coefficient=4)
    phys, _ = Matiere.objects.get_or_create(nom="Physique-Chimie", coefficient=4)
    svt, _ = Matiere.objects.get_or_create(nom="SVT", coefficient=3)
    ang, _ = Matiere.objects.get_or_create(nom="Anglais", coefficient=3)
    matieres = [maths, fr, phys, svt, ang]
    print(f"OK: {len(matieres)} matieres creees.")

    # 2. Utilisateurs existants (recuperation)
    try:
        prof_user = CustomUser.objects.get(username='professeur')
        prof_profile = prof_user.prof_profile
        eleve_user = CustomUser.objects.get(username='eleve')
        eleve_profile = eleve_user.eleve_profile
    except Exception as e:
        print(f"Erreur: Assure-toi que les comptes 'professeur' et 'eleve' existent. {e}")
        return

    # 3. Classe
    classe_td, _ = Classe.objects.get_or_create(
        nom="Terminale D",
        defaults={
            'niveau': 'LYCEE',
            'annee_scolaire': '2023-2024',
            'professeur_principal': prof_profile
        }
    )
    print(f"OK: Classe '{classe_td.nom}' creee.")

    # 4. Attributions
    for mat in matieres:
        AttributionProfesseur.objects.get_or_create(
            classe=classe_td,
            matiere=mat,
            professeur=prof_profile
        )
    print("OK: Attributions prof -> matieres effectuees.")

    # 5. Inscription
    InscriptionEleve.objects.get_or_create(
        eleve=eleve_profile,
        classe=classe_td,
        defaults={'date_inscription': date.today()}
    )
    print(f"OK: Eleve '{eleve_user.username}' inscrit en {classe_td.nom}.")

    # 6. Emploi du temps (quelques creneaux)
    jours = ['LUNDI', 'MARDI', 'MERCREDI', 'JEUDI', 'VENDREDI']
    for i, jour in enumerate(jours):
        mat = matieres[i % len(matieres)]
        EmploiDuTemps.objects.get_or_create(
            classe=classe_td,
            matiere=mat,
            professeur=prof_profile,
            jour=jour,
            defaults={
                'heure_debut': '08:00',
                'heure_fin': '10:00',
                'salle': f"Salle {100+i}"
            }
        )
    print("OK: Emploi du temps genere.")

    # 7. Notes
    for mat in matieres:
        Note.objects.get_or_create(
            eleve=eleve_profile,
            matiere=mat,
            type_evaluation='DEVOIR',
            trimestre=1,
            defaults={
                'valeur': random.randint(10, 18),
                'date_saisie': date.today()
            }
        )
    print("OK: Notes 1er trimestre saisies.")

    # 8. Discipline
    Absence.objects.get_or_create(
        eleve=eleve_profile,
        date_absence=date.today() - timedelta(days=2),
        defaults={'matiere': maths, 'justifiee': False, 'motif': 'Panne de reveil'}
    )
    Retard.objects.get_or_create(
        eleve=eleve_profile,
        date_retard=date.today(),
        defaults={'matiere': fr, 'duree_minutes': 15}
    )
    print("OK: Records de discipline crees.")

    # 9. Finance
    frais_inscription, _ = FraisScolarite.objects.get_or_create(
        classe=classe_td,
        type_frais='INSCRIPTION',
        defaults={'montant': 50000, 'date_limite': date.today() + timedelta(days=30)}
    )
    frais_t1, _ = FraisScolarite.objects.get_or_create(
        classe=classe_td,
        type_frais='TRANCHE1',
        defaults={'montant': 150000, 'date_limite': date.today() + timedelta(days=60)}
    )
    
    echeancier, _ = EcheancierEleve.objects.get_or_create(
        eleve=eleve_profile,
        frais=frais_inscription
    )
    # Simulation d'un paiement partiel
    Paiement.objects.create(
        echeancier=echeancier,
        montant=30000,
        mode_paiement='ESPECES',
        statut='VALIDE',
        reference='REF-INSCRIPTION-01'
    )
    print("OK: Finance (frais et paiement partiel) generee.")

    # 10. Communication
    MessageClasse.objects.create(
        classe=classe_td,
        expediteur=prof_user,
        contenu="Bonjour a tous, n'oubliez pas d'apporter vos calculatrices demain pour le cours de Maths."
    )
    MessageClasse.objects.create(
        classe=classe_td,
        expediteur=eleve_user,
        contenu="D'accord Monsieur, merci pour le rappel !"
    )
    
    # Parent (a creer pour test parent dashboard)
    parent_user, _ = CustomUser.objects.get_or_create(username='parent')
    parent_user.set_password('parent123')
    parent_user.role = 'PARENT'
    parent_user.first_name = 'Jean'
    parent_user.last_name = 'Abdou'
    parent_user.save()
    parent_profile, _ = ParentProfile.objects.get_or_create(user=parent_user, defaults={'adresse': 'Quartier Plateau, Niamey'})
    
    NotificationParent.objects.create(
        parent=parent_profile,
        titre="Absence de votre enfant",
        message="Nous vous informons que Fatima est absente au cours de Mathematiques du 14/03/2026.",
        type_notification='ABSENCE'
    )
    print("OK: Messages et notifications crees.")

    print("\n--- PEUPLEMENT TERMINE AVEC SUCCES ---")

if __name__ == "__main__":
    seed()
