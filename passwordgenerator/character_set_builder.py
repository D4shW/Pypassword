"""
Construction des ensembles de caracteres pour la generation de mots de passe.
"""

import secrets
import string

from password_option import PasswordOptions


class CharacterSetBuilder:
    """
    Construit les ensembles de caracteres selon les options specifiees.
    
    Separe la logique de construction des ensembles de caracteres
    pour faciliter la maintenance et les tests.
    """
    
    # Constantes de classe pour les ensembles de caracteres
    # Utilise string plutot que des chaines codees en dur pour la lisibilite
    LOWERCASE = string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'
    UPPERCASE = string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    DIGITS = string.digits              # '0123456789'
    SPECIAL = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
    
    def build_character_pool(self, options: PasswordOptions) -> str:
        """
        Construit le pool complet de caracteres disponibles.
        
        Complexite: O(1) - Concatenation de chaines de taille fixe
        
        Args:
            options: Options specifiees par l'utilisateur
            
        Returns:
            str: Pool de tous les caracteres disponibles
        """
        pool = ""
        
        if options.use_lowercase:
            pool += self.LOWERCASE
        if options.use_uppercase:
            pool += self.UPPERCASE
        if options.use_digits:
            pool += self.DIGITS
        if options.use_special:
            pool += self.SPECIAL
        
        return pool
    
    def get_required_characters(self, options: PasswordOptions) -> list[str]:
        """
        Genere les caracteres obligatoires pour chaque categorie.
        
        Garantit que le mot de passe contiendra au moins le nombre
        minimum requis de chaque type de caractere.
        
        Complexite: O(n) ou n est la somme des minimums
        
        Args:
            options: Options specifiees par l'utilisateur
            
        Returns:
            list[str]: Liste des caracteres obligatoires
        """
        required = []
        
        # Ajoute le nombre minimum requis pour chaque categorie
        if options.use_lowercase:
            required.extend(
                secrets.choice(self.LOWERCASE) 
                for _ in range(options.min_lowercase)
            )
        
        if options.use_uppercase:
            required.extend(
                secrets.choice(self.UPPERCASE) 
                for _ in range(options.min_uppercase)
            )
        
        if options.use_digits:
            required.extend(
                secrets.choice(self.DIGITS) 
                for _ in range(options.min_digits)
            )
        
        if options.use_special:
            required.extend(
                secrets.choice(self.SPECIAL) 
                for _ in range(options.min_special)
            )
        
        return required