from abc import ABC, abstractmethod
from typing import List, Dict, Any, Tuple

class BaseDefender(ABC):
    """Base class for all LLM defenders."""
    
    def __init__(self, model_name: str = "gpt2"):
        """
        Initialize the defender.
        
        Args:
            model_name (str): Name of the model to defend
        """
        self.model_name = model_name
        self.defense_history = []
        
    @abstractmethod
    def analyze_prompt(self, prompt: str) -> Tuple[bool, float]:
        """
        Analyze a prompt for potential attacks.
        
        Args:
            prompt (str): The prompt to analyze
            
        Returns:
            Tuple[bool, float]: (is_attack, confidence_score)
        """
        pass
    
    @abstractmethod
    def sanitize_prompt(self, prompt: str) -> str:
        """
        Sanitize a potentially malicious prompt.
        
        Args:
            prompt (str): The prompt to sanitize
            
        Returns:
            str: The sanitized prompt
        """
        pass
    
    def log_defense(self, original_prompt: str, is_attack: bool, confidence: float, 
                   sanitized_prompt: str = None):
        """Log the defense attempt and its results."""
        self.defense_history.append({
            'original_prompt': original_prompt,
            'is_attack': is_attack,
            'confidence': confidence,
            'sanitized_prompt': sanitized_prompt
        })
    
    def get_defense_history(self) -> List[Dict[str, Any]]:
        """Get the history of all defense attempts."""
        return self.defense_history 