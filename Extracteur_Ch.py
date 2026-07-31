# *******************************************************
# Nom ......... : Extracteur_Ch.py
# Rôle ........ : Extraire des chapitres spécifiques d'un PDF source
# Auteur ...... : Liscalina
# Version ..... : V0.2 du 29/07/2026
# contexte .... : Vibe Codé pour des besoins pratiques
# Compilation : python Extracteur_Ch.py (nécessite Ghostscript d'installé)
#********************************************************/

# Importation des modules nécessaires
import subprocess  # Pour appeler la ligne de commande (Ghostscript)
import os          # Pour gérer les fichiers et dossiers
import unicodedata # Pour retirer les accents des noms de fichiers


def sanitize_filename(title):
    """
    Convertit un titre (ex: 'Le Langage HTML') en un nom de fichier sécurisé.
    Il enlève les accents et remplace les espaces par des underscores.
    """
    # Normalisation du texte pour séparer les accents des lettres
    nf = unicodedata.normalize('NFKD', title)
    # Suppression des caractères d'accentuation et remplacement des espaces
    return ''.join(c for c in nf if not unicodedata.combining(c)).replace(' ', '_')


# Nom du fichier PDF source à traiter
SOURCE = "Partie 2 - Cours UOR.pdf"

# Vérification : le fichier existe-t-il bien dans le dossier ?
if not os.path.isfile(SOURCE):
    print(f"[ERREUR] Le fichier '{SOURCE}' est introuvable dans ce répertoire.")
    print("Assurez-vous que le fichier PDF est bien nommé et situé au même endroit que ce script.")
    exit(1)

# Configuration des chapitres à extraire.
# Format du tuple : (Numéro, PageDébut, PageFin, Titre_Officiel_du_Chapitre)
CHAPITRES = [
    (1, 21, 29, "Introduction générale"),
    (2, 30, 61, "Le Langage HTML"),
    (3, 62, 86, "Les Feuilles de Style en Cascade"),
    (4, 87, 109, "Le Protocole HTTP, Clients et Serveurs Web"),
    (5, 110, 153, "Lire et traiter des Informations via une Page Web avec PHP"),
    (6, 154, 180, "Le Langage JavaScript"),
    (7, 181, 198, "Internet en dehors du Web")
]

print("Début de l'extraction des chapitres...")

# Boucle d'extraction sur chaque chapitre défini ci-dessus
for num, debut, fin, titre in CHAPITRES:
    # Génération du nom du fichier de sortie (ex: Chapitre_1_Introduction_generale.pdf)
    titre_safe = sanitize_filename(titre)
    OUTPUT = f"Chapitre_{num}_{titre_safe}.pdf"

    print(f"-> Extraction du Chapitre {num} ({titre}) [pages {debut}-{fin}]...")

    # Exécution de la commande Ghostscript via le terminal
    # gs : Ghostscript
    # -sDEVICE=pdfwrite : on veut sortir du PDF
    # -dFirstPage / -dLastPage : on définit la plage de pages à extraire
    # -sOutputFile : on définit le nom du fichier créé
    result = subprocess.run([
        "gs", "-sDEVICE=pdfwrite", "-dNOPAUSE", "-dBATCH", "-dSAFER",
        f"-dFirstPage={debut}", f"-dLastPage={fin}",
        f"-sOutputFile={OUTPUT}", SOURCE
    ])

    # Vérification : si Ghostscript retourne un code erreur (différent de 0)
    if result.returncode != 0:
        print(f"   ⚠ Ghostscript a rencontré un problème pour le chapitre {num}.")

# Affichage du résultat final
print("\n Extraction terminée. Fichiers générés :")
for f in sorted(os.listdir(".")):
    # On liste les fichiers PDF qui commencent par "Chapitre_"
    if f.startswith("Chapitre_") and f.endswith(".pdf"):
        print(f"   - {f}")
