# PyPassword

Générateur de mots de passe sécurisés en Python, conçu selon les meilleures pratiques de développement logiciel.

## Description

PyPassword est une application en ligne de commande permettant de générer des mots de passe cryptographiquement sécurisés avec des contraintes personnalisables. Le projet met l'accent sur la qualité du code, la séparation des responsabilités et la sécurité.

## Caractéristiques

- Génération cryptographiquement sécurisée utilisant le module `secrets`
- Minuscules incluses par défaut pour compléter le mot de passe
- Configuration flexible des types de caractères optionnels (majuscules, chiffres, caractères spéciaux)
- Contraintes de composition personnalisables (nombre minimum par catégorie)
- Validation automatique des mots de passe générés
- Logging structuré des opérations
- Architecture modulaire et testable

## Installation

### Prérequis

- Python 3.10 ou supérieur

### Installation standard

Pour commencer il faut cloner le repository

```bash
git clone https://github.com/D4shW/Pypassword.git
```

Puis utiliser la commande

```bash
cd passwordgenerator
```

Aucune dépendance externe n'est requise. Le projet utilise uniquement la bibliothèque standard Python.

## Utilisation

### Utilisation interactive

Lancez l'application en mode interactif :

```bash
python main.py
```

Le programme vous guidera à travers les étapes suivantes :

1. Définition de la longueur du mot de passe
2. Sélection des types de caractères optionnels (majuscules, chiffres, caractères spéciaux)
3. Spécification du nombre minimum de caractères par catégorie sélectionnée
4. Génération et affichage du mot de passe (les caractères restants seront des minuscules)

### Utilisation programmatique

```python
from password_option import PasswordOptions
from generator_factory import create_password_generator

# Configuration des options
# Les minuscules sont toujours incluses par défaut
options = PasswordOptions(
    length=16,
    use_lowercase=True,
    use_uppercase=True,
    use_digits=True,
    use_special=True,
    min_lowercase=6,  # Les caractères restants après les autres minimums
    min_uppercase=2,
    min_digits=2,
    min_special=2
)

# Génération du mot de passe
generator = create_password_generator()
password = generator.generate(options)
print(f"Mot de passe généré : {password}")
```

## Exemple

```
=== Secure Password Generator ===

Password length (minimum 1): 16

Select additional character types to include:
(Lowercase letters will be automatically included to fill)

Include uppercase letters (A-Z)? (Y/n): Y
Include digits (0-9)? (Y/n): Y
Include special characters (!@#$...)? (Y/n): Y

Define the minimum number of characters for each category:
Minimum uppercase letters (1-16): 3
Minimum digits (1-13): 3
Minimum special characters (1-10): 3

Generating...

==================================================
Generated password: aB3!xY7@mK9#pQ2$
==================================================
(7 remaining character(s) will be filled with lowercase letters)
```

## Structure du projet

```
pypassword/
├── main.py                      # Point d'entrée de l'application
├── password_generator.py        # Générateur principal
├── password_option.py           # Modèle de données des options
├── password_validator.py        # Validation des mots de passe
├── character_set_builder.py     # Construction des ensembles de caractères
├── generator_factory.py         # Factory pour l'instanciation
└── logger_config.py             # Configuration du système de logging
README.md
```

### Architecture

Le projet suit les principes SOLID :

- **Single Responsibility** : Chaque classe a une responsabilité unique
- **Open/Closed** : Extension possible sans modification du code existant
- **Liskov Substitution** : Les dépendances sont injectées via des abstractions
- **Interface Segregation** : Interfaces minimales et ciblées
- **Dependency Inversion** : Dépendance aux abstractions, pas aux implémentations

## Sécurité

PyPassword utilise le module `secrets` de Python pour garantir une génération cryptographiquement sécurisée :

- Utilisation de `secrets.choice()` pour la sélection de caractères
- Mélange avec `secrets.SystemRandom().shuffle()` pour éviter les patterns prévisibles
- Pas d'utilisation du module `random` qui n'est pas adapté aux cas d'usage cryptographiques

## Validation

Le système de validation intégré vérifie automatiquement que chaque mot de passe généré respecte les contraintes spécifiées :

- Longueur exacte
- Nombre minimum de caractères par catégorie
- Présence des types de caractères requis

## Logging

L'application journalise les opérations importantes :

- Génération de mots de passe
- Validation réussie ou échouée
- Erreurs de configuration
- Interruptions utilisateur

Format des logs :
```
%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

## Complexité algorithmique

- **Génération** : O(n) où n est la longueur du mot de passe
- **Validation** : O(n) avec un seul parcours du mot de passe
- **Construction du pool** : O(1) (concaténation de chaînes de taille fixe)

## Contribution

Les contributions sont les bienvenues. Pour les changements majeurs, veuillez d'abord ouvrir une issue pour discuter des modifications proposées.

### Standards de code

- PEP 8 pour le style de code
- Type hints pour toutes les signatures de fonctions
- Docstrings au format Google
- Commentaires explicatifs pour la logique complexe

## Licence

Ce projet est fourni à des fins éducatives et de démonstration.

## Auteur

Benjamin ROUANNES
.