"""
Point d'entree principal de l'application.
"""

from password_option import PasswordOptions
from generator_factory import create_password_generator
from password_validator import PasswordValidator
from logger_config import setup_logger

logger = setup_logger(__name__)


def get_user_input() -> PasswordOptions:
    """
    Collecte les preferences utilisateur via l'entree standard.
    
    Separe la logique de collecte des donnees de la logique metier
    pour faciliter les tests et la modification de l'interface.
    
    Les minuscules sont toujours incluses par defaut pour completer
    le mot de passe apres les autres categories.
    
    Returns:
        PasswordOptions: Options configurees par l'utilisateur
        
    Raises:
        ValueError: Si les entrees utilisateur sont invalides
    """
    print("\n=== Secure Password Generator ===\n")
    
    # Collecte de la longueur
    # Boucle jusqu'a obtenir une valeur valide pour eviter les crashes
    while True:
        try:
            length = int(input("Password length (minimum 1): "))
            if length < 1:
                print("Error: Length must be greater than 0")
                continue
            break
        except ValueError:
            print("Error: Please enter an integer")
    
    print("\nSelect additional character types to include:")
    print("(Lowercase letters will be automatically included to fill)\n")
    
    # Collecte des options de caracteres (sauf minuscules qui sont par defaut)
    use_uppercase = input("Include uppercase letters (A-Z)? (Y/n): ").lower() != 'n'
    use_digits = input("Include digits (0-9)? (Y/n): ").lower() != 'n'
    use_special = input("Include special characters (!@#$...)? (Y/n): ").lower() != 'n'
    
    # Collecte des quantites minimales pour chaque categorie activee
    # Soustrait progressivement les minimums de la longueur disponible
    remaining_length = length
    min_uppercase = 0
    min_digits = 0
    min_special = 0
    
    print("\nDefine the minimum number of characters for each category:")
    
    if use_uppercase:
        while True:
            try:
                min_uppercase = int(input(f"Minimum uppercase letters (1-{remaining_length}): "))
                if min_uppercase < 1 or min_uppercase > remaining_length:
                    print(f"Error: Number must be between 1 and {remaining_length}")
                    continue
                remaining_length -= min_uppercase
                break
            except ValueError:
                print("Error: Please enter an integer")
    
    if use_digits:
        while True:
            try:
                min_digits = int(input(f"Minimum digits (1-{remaining_length}): "))
                if min_digits < 1 or min_digits > remaining_length:
                    print(f"Error: Number must be between 1 and {remaining_length}")
                    continue
                remaining_length -= min_digits
                break
            except ValueError:
                print("Error: Please enter an integer")
    
    if use_special:
        while True:
            try:
                min_special = int(input(f"Minimum special characters (1-{remaining_length}): "))
                if min_special < 1 or min_special > remaining_length:
                    print(f"Error: Number must be between 1 and {remaining_length}")
                    continue
                remaining_length -= min_special
                break
            except ValueError:
                print("Error: Please enter an integer")
    
    # Les minuscules completent automatiquement avec les caracteres restants
    min_lowercase = remaining_length
    
    if remaining_length > 0:
        print(f"\n{remaining_length} remaining character(s) will be filled with lowercase letters")
    
    return PasswordOptions(
        length=length,
        use_lowercase=True,  # Toujours True par defaut
        use_uppercase=use_uppercase,
        use_digits=use_digits,
        use_special=use_special,
        min_lowercase=min_lowercase,
        min_uppercase=min_uppercase,
        min_digits=min_digits,
        min_special=min_special
    )


def main():
    """
    Point d'entree principal pour demonstration.
    
    Collecte les preferences utilisateur, genere le mot de passe,
    et valide le resultat.
    """
    try:
        options = get_user_input()
        
        print("\nGenerating...\n")
        
        generator = create_password_generator()
        password = generator.generate(options)
        
        validator = PasswordValidator()
        is_valid = validator.validate(password, options)
        
        if is_valid:
            print("=" * 50)
            print(f"Generated password: {password}")
            print("=" * 50)
            logger.info("Validation successful")
        else:
            print("Error: Generated password does not meet constraints")
            logger.error("Generated password does not meet constraints")
            
    except ValueError as e:
        print(f"\nConfiguration error: {e}")
        logger.error(f"Configuration error: {e}")
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        logger.info("Operation cancelled by user")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        logger.error(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()