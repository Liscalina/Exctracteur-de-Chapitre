import subprocess
import os
import unicodedata

def sanitize_filename(title):
    """Convertit un titre en nom de fichier sécurisé (sans accents ni espaces)."""
    nf = unicodedata.normalize('NFKD', title)
    return ''.join(c for c in nf if not unicodedata.combining(c)).replace(' ', '_')

SOURCE = "Architecture des Ordinateurs V1.2.pdf"

if not os.path.isfile(SOURCE):
    print(f"[ERREUR] Le fichier '{SOURCE}' est introuvable dans ce répertoire.")
    exit(1)

# Format : (Numéro, PageDébut, PageFin, Titre_Officiel_du_Chapitre)
CHAPITRES = [
    (1, 22, 38, "Généralités sur les Ordinateurs"),
    (2, 39, 63, "Représentation des Nombres Entiers Positifs"),
    (3, 64, 86, "Opérations en Binaire & Nombres Signés"),
    (4, 87, 123, "Représentation des Nombres Flottants et des Caractères"),
    (5, 124, 150, "Algèbre de Boole"),
    (6, 151, 180, "Portes Logiques et Circuits Combinatoires"),
    (7, 181, 196, "Mémoires et Circuits séquentiels"),
    (8, 197, 209, "Automates"),
    (9, 210, 221, "Architecture des Machines"),
    (10, 222, 240, "L’Ordinateur en Papier")
]

print("Début de l'extraction des chapitres...")
for num, debut, fin, titre in CHAPITRES:
    # Génération du nom : Chapitre_X_NomDuChapitre.pdf
    titre_safe = sanitize_filename(titre)
    OUTPUT = f"Chapitre_{num}_{titre_safe}.pdf"

    print(f"-> Extraction du Chapitre {num} ({titre}) [pages {debut}-{fin}]...")

    result = subprocess.run([
        "gs", "-sDEVICE=pdfwrite", "-dNOPAUSE", "-dBATCH", "-dSAFER",
        f"-dFirstPage={debut}", f"-dLastPage={fin}",
        f"-sOutputFile={OUTPUT}", SOURCE
    ])

    if result.returncode != 0:
        print(f"   ⚠ Ghostscript a rencontré un problème pour le chapitre {num}.")

print("\n✅ Extraction terminée. Fichiers générés :")
for f in sorted(os.listdir(".")):
    if f.startswith("Chapitre_") and f.endswith(".pdf"):
        print(f"   - {f}")