"""
Validation des mots de passe generes.
"""

from password_option import PasswordOptions
from character_set_builder import CharacterSetBuilder
from logger_config import setup_logger

logger = setup_logger(__name__)


class PasswordValidator:
    """
    Valide qu'un mot de passe respecte les contraintes specifiees.
    
    Separe la responsabilite de validation pour permettre des tests
    independants et une reutilisation potentielle.
    """
    
    @staticmethod
    def validate(password: str, options: PasswordOptions) -> bool:
        """
        Verifie que le mot de passe contient au moins le nombre minimum
        de caracteres de chaque categorie selectionnee.
        
        Complexite: O(n) ou n est la longueur du mot de passe
        Parcourt le mot de passe une fois pour compter chaque type
        
        Args:
            password: Mot de passe a valider
            options: Options utilisees pour la generation
            
        Returns:
            bool: True si valide, False sinon
        """
        # Compte le nombre de chaque type de caractere
        # Complexite: O(n) avec un seul parcours du mot de passe
        count_lowercase = sum(1 for c in password if c in CharacterSetBuilder.LOWERCASE)
        count_uppercase = sum(1 for c in password if c in CharacterSetBuilder.UPPERCASE)
        count_digits = sum(1 for c in password if c in CharacterSetBuilder.DIGITS)
        count_special = sum(1 for c in password if c in CharacterSetBuilder.SPECIAL)
        
        # Verifie que chaque categorie respecte son minimum
        if options.use_lowercase and count_lowercase < options.min_lowercase:
            logger.warning(
                f"Validation echouee: {count_lowercase} minuscules au lieu de {options.min_lowercase}"
            )
            return False
        
        if options.use_uppercase and count_uppercase < options.min_uppercase:
            logger.warning(
                f"Validation echouee: {count_uppercase} majuscules au lieu de {options.min_uppercase}"
            )
            return False
        
        if options.use_digits and count_digits < options.min_digits:
            logger.warning(
                f"Validation echouee: {count_digits} chiffres au lieu de {options.min_digits}"
            )
            return False
        
        if options.use_special and count_special < options.min_special:
            logger.warning(
                f"Validation echouee: {count_special} caracteres speciaux au lieu de {options.min_special}"
            )
            return False
        
        return True
