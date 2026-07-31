# *******************************************************
# Nom ......... : Extracteur_Ch.py
# Rôle ........ : Extraire des chapitres spécifiques d'un PDF source
# Auteur ...... : Liscalina
# Version ..... : V0.2 du 29/07/2026
# contexte .... : Vibe Codé pour des besoins pratiques
# Compilation . : python Extracteur_Ch.py (nécessite Ghostscript d'installé)
#********************************************************/

# Extracteur de Chapitres PDF

Ce script Python permet de découper un fichier PDF unique en plusieurs fichiers PDF distincts, un par chapitre, en se basant sur des plages de pages prédéfinies.

## Prérequis

Avant d'exécuter le script, vous devez installer Ghostscript, l'outil en ligne de commande utilisé pour manipuler les fichiers PDF.

### Installation de Ghostscript

- MacOS (via Homebrew) :
  brew install ghostscript

- Linux (Ubuntu/Debian) :
  sudo apt-get install ghostscript

- Windows :
  Téléchargez l'installeur sur le site officiel de Ghostscript (https://www.ghostscript.com/download/gsdnld.html) et assurez-vous que l'exécutable gs.exe est dans votre variable d'environnement PATH.

### Configuration Python

Le script utilise l'environnement virtuel venv.

1. Assurez-vous d'être dans le dossier du projet.
2. Activez l'environnement virtuel :
   - MacOS/Linux :
     source venv/bin/activate
   - Windows (CMD) :
     venv\Scripts\activate
   - Windows (PowerShell) :
     venv\Scripts\Activate.ps1

## Utilisation

1. Placez votre fichier PDF principal dans le même dossier que le script (dec1.py).
2. Modifiez la variable SOURCE au début du script si le nom de votre fichier est différent :
   SOURCE = "NomDeVotreFichier.pdf"
3. Modifiez la liste CHAPITRES si les plages de pages ne correspondent pas à votre document :
   CHAPITRES = [
       (1, 22, 38),   # (Numéro, PageDébut, PageFin)
       (2, 39, 63),
       # ...
   ]
4. Lancez le script dans votre terminal :
   python3 dec1.py

## Sortie

Le script générera plusieurs fichiers PDF dans le dossier courant :
- Chapitre_1.pdf
- Chapitre_2.pdf
- ...
- Chapitre_10.pdf

Les fichiers conservent uniquement les pages spécifiées pour chaque chapitre.

## Structure du projet

PY - Extracteur de chapitre/
├── venv/             # Environnement virtuel Python
├── dec1.py           # Script principal
├── README.md         # Ce fichier
└── Architecture des Ordinateurs V1.2.pdf # Fichier source (à placer ici)

## Licence

Ce script est fourni à titre éducatif pour l'usage personnel.
