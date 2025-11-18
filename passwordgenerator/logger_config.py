"""
Configuration centralisee du systeme de logging.

Separe la configuration du logging pour permettre une modification
sans impacter les autres modules.
"""

import logging


def setup_logger(name: str) -> logging.Logger:
    """
    Configure et retourne un logger pour le module specifie.
    
    Centralise la configuration pour garantir l'homogeneite
    des logs a travers l'application.
    
    Args:
        name: Nom du module utilisant le logger
        
    Returns:
        logging.Logger: Logger configure
    """
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    
    return logger
