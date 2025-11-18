"""
Modele de donnees pour les options de generation de mot de passe.
"""

from dataclasses import dataclass


@dataclass
class PasswordOptions:
    """
    Encapsule les options de generation de mot de passe.
    
    Utilise dataclass pour eviter le boilerplate et garantir l'immutabilite
    des configurations une fois creees.
    
    Les minuscules sont toujours incluses par defaut.
    """
    length: int
    use_lowercase: bool
    use_uppercase: bool
    use_digits: bool
    use_special: bool
    min_lowercase: int = 0
    min_uppercase: int = 0
    min_digits: int = 0
    min_special: int = 0
    
    def __post_init__(self):
        """
        Valide les options apres initialisation.
        
        La validation post-init previent la creation d'objets invalides
        plutot que de decouvrir les erreurs plus tard dans le flux.
        """
        if self.length < 1:
            raise ValueError("Length must be greater than 0")
        
        # Les minuscules sont toujours incluses
        if not self.use_lowercase:
            raise ValueError("Lowercase letters must always be included")
        
        # Au moins les minuscules sont presentes (toujours True)
        if not any([self.use_lowercase, self.use_uppercase, 
                    self.use_digits, self.use_special]):
            raise ValueError("At least one category must be selected")
        
        # Valide que les minimums correspondent aux categories activees
        # Les minuscules doivent avoir au moins 1 caractere si aucune autre categorie
        if self.use_lowercase and self.min_lowercase < 1:
            raise ValueError("Minimum lowercase must be at least 1")
        if self.use_uppercase and self.min_uppercase < 1:
            raise ValueError("Minimum uppercase must be at least 1")
        if self.use_digits and self.min_digits < 1:
            raise ValueError("Minimum digits must be at least 1")
        if self.use_special and self.min_special < 1:
            raise ValueError("Minimum special characters must be at least 1")
        
        # Valide que la somme des minimums ne depasse pas la longueur totale
        total_min = self.min_lowercase + self.min_uppercase + self.min_digits + self.min_special
        if total_min > self.length:
            raise ValueError(
                f"Sum of minimums ({total_min}) exceeds total length ({self.length})"
            )
        
        # Valide que la somme des minimums est exactement egale a la longueur
        # car les minuscules completent automatiquement
        if total_min != self.length:
            raise ValueError(
                f"Sum of minimums ({total_min}) must equal total length ({self.length})"
            )