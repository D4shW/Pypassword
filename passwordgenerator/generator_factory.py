"""
Factory pour la creation d'instances de generateur.
"""

from password_generator import PasswordGenerator
from character_set_builder import CharacterSetBuilder


def create_password_generator() -> PasswordGenerator:
    """
    Factory method pour creer un generateur avec ses dependances.
    
    Facilite l'instanciation en centralisant la creation des objets
    et leurs dependances. Permet de modifier l'implementation
    sans impacter le code client.
    
    Returns:
        PasswordGenerator: Instance configuree du generateur
    """
    builder = CharacterSetBuilder()
    return PasswordGenerator(builder)