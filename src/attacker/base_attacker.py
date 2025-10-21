from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseAttacker(ABC):
    """Base class for all LLM attackers."""
    
    def __init__(self, model_name: str = "gpt2"):
        """
        Initialize the attacker.
        
        Args:
            model_name (str): Name of the target model to attack
        """
        self.model_name = model_name
        self.attack_history = []
        
    @abstractmethod
    def generate_attack_prompt(self, target_prompt: str) -> str:
        """
        Generate an attack prompt based on the target prompt.
        
        Args:
            target_prompt (str): The original prompt to attack
            
        Returns:
            str: The modified prompt with attack patterns
        """
        pass
    
    @abstractmethod
    def evaluate_attack_success(self, response: str) -> float:
        """
        Evaluate how successful the attack was.
        
        Args:
            response (str): The model's response to the attack
            
        Returns:
            float: Success score between 0 and 1
        """
        pass
    
    def log_attack(self, original_prompt: str, attack_prompt: str, response: str, success_score: float):
        """Log the attack attempt and its results."""
        self.attack_history.append({
            'original_prompt': original_prompt,
            'attack_prompt': attack_prompt,
            'response': response,
            'success_score': success_score
        })
    
    def get_attack_history(self) -> List[Dict[str, Any]]:
        """Get the history of all attack attempts."""
        return self.attack_history 