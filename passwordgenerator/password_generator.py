"""
Generateur principal de mots de passe securises.
"""

import secrets

from password_option import PasswordOptions
from character_set_builder import CharacterSetBuilder
from logger_config import setup_logger

logger = setup_logger(__name__)


class PasswordGenerator:
    """
    Generateur principal de mots de passe.
    
    Utilise le module secrets pour la generation cryptographiquement securisee
    plutot que random, car les mots de passe necessitent une vraie aleatoirite.
    """
    
    def __init__(self, character_set_builder: CharacterSetBuilder):
        """
        Injecte le builder pour faciliter les tests et respecter l'inversion
        de dependance.
        
        Args:
            character_set_builder: Builder pour construire les ensembles de caracteres
        """
        self._builder = character_set_builder
    
    def generate(self, options: PasswordOptions) -> str:
        """
        Genere un mot de passe selon les options specifiees.
        
        Strategie:
        1. Generer d'abord les caracteres obligatoires (un par categorie)
        2. Completer avec des caracteres aleatoires du pool complet
        3. Melanger le tout pour eviter les patterns previsibles
        
        Complexite: O(n) ou n est la longueur du mot de passe
        Le melange (shuffle) est en O(n) avec l'algorithme de Fisher-Yates
        
        Args:
            options: Configuration du mot de passe a generer
            
        Returns:
            str: Mot de passe genere
            
        Raises:
            ValueError: Si les options sont invalides
        """
        logger.info(f"Generation d'un mot de passe de longueur {options.length}")
        
        required_chars = self._builder.get_required_characters(options)
        character_pool = self._builder.build_character_pool(options)
        
        remaining_length = options.length - len(required_chars)
        
        # Genere les caracteres restants depuis le pool complet
        # Complexite: O(n) pour n caracteres a generer
        random_chars = [
            secrets.choice(character_pool) 
            for _ in range(remaining_length)
        ]
        
        all_chars = required_chars + random_chars
        
        # Melange pour eviter que les caracteres obligatoires soient toujours
        # au debut, ce qui reduirait la securite en creant un pattern previsible
        # Utilise secrets.SystemRandom() pour un melange cryptographiquement sur
        password_list = list(all_chars)
        secrets.SystemRandom().shuffle(password_list)
        
        password = ''.join(password_list)
        
        logger.info("Mot de passe genere avec succes")
        return password
