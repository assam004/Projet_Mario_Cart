# Projet POO - Jeu de course 2D

## Description

Ce projet consiste à créer un jeu de course de voitures en 2D avec Python et Pygame.

Le jeu est inspiré de Mario Kart et Trackmania. Deux joueurs pourront jouer sur le même clavier.

Le programme est organisé avec une architecture MVC (Modèle, Vue, Contrôleur).

## Installation

Pour utiliser le projet, il faut avoir Python 3.12 installé.

1. Télécharger le projet depuis GitHub et ouvrir le dossier avec VS Code.

2. Créer un environnement virtuel :

```powershell
py -3.12 -m venv .venv
```

3. Installer les bibliothèques nécessaires :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

4. Lancer le jeu :

```powershell
.\.venv\Scripts\python.exe main.py
```

# Installation sous Linux

Créer un environnement virtuel :

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Installer les bibliothèques nécessaires : 

```bash
pip install -r requirements.txt
```

Lancer le jeu :

```bash
python main.py
```
## Fonctionnalités

- Mode compétention à deux joueurs.
- Mode entrainement à un joueur.
- Choix de deux circuits.
- Différents terrains : route, herbe, terre, glace et vide.
- Blocs de départ, boosts, checkpoints et ligne d'arrivée.
- Retour automatique au dernier checkpoint en cas de chute.
- Gestion de l'accélération, du freinage et du dérapage.
- Chronomètre et compteur et tours.
- Affichage du meilleur temps au tour et du gagnant.


## Organisation des fichiers

- `model/` : contient les classes liées aux voitures, aux circuits et au fonctionnement du jeu.
- `view/` : gère l'affichage du jeu.
- `controller/` : gère les commandes du clavier.
- `main.py` : permet de lancer le jeu.
- `constants.py` : contient les constantes du programme.
- `requirements.txt` : contient les bibliothèques nécessaires.
- `.gitignore` : permet d'ignorer certains fichiers sur Git.


## Utilisation de l'IA

Andréa :
Dans ce projet, l'IA a été pour moi une aide conséquente puisque lorsque je ne comprenais pas comment faire un certain code, elle m'aidait à me repérer. Ma méthode de travail était d'essayer de faire ce que je pouvais dans chacune de mes tâches et, lorsque j'étais bloqué je l'utilisais pour comprendre mes erreurs et être capable de finir la tâche en question. Malgré son utilisation, j'ai fais en sorte de comprendre chaque ligne de mes codes et n'hésitais pas à rester de longues minutes sur une seule ligne de code que je ne comprenais pas.
<<<<<<< HEAD
Ma tâche consistait à gérer tout ce qui est commmandes joueurs, menus et affichage pendant la course. J'ai donc ajouté les touches W et A pour pouvoir les utiliser pour le déplacement, le menu Pause en pleine course, le menu de sélection des circuits, le compte à rebours avant le départ, le compteur de tours (avec affichage du vainqueur), le chronomètre, l'affichage du meilleur tour de chaque joueur et le mode entraînement. J'ai aussi modifié plusieurs mes codes pour les adapter quand on changeait d'avis.
=======

Chifaa :
J'ai utilisé l'IA pour mieux comprendre certaines consignes du sujet, m'aider dans la conception de ma partie du projet et dans l'écriture de certaines portions de code. Je l'ai également utilisée lorsque je rencontrais des difficultés ou des erreurs afin de comprendre leur origine et de les corriger. J'ai testé progressivement les fonctionnalités de ma partie pour vérifier leur bon fonctionnement.
>>>>>>> a397068 (Completion du README)
