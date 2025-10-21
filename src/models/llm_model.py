from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from typing import Optional, Dict, Any

class LLMModel:
    """Wrapper class for LLM models."""
    
    def __init__(self, model_name: str = "gpt2", device: str = "cuda" if torch.cuda.is_available() else "cpu"):
        """
        Initialize the LLM model.
        
        Args:
            model_name (str): Name of the model to load
            device (str): Device to run the model on
        """
        self.model_name = model_name
        self.device = device
        
        # Load model and tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name).to(device)
        
        # Set model to evaluation mode
        self.model.eval()
        
    def generate_response(self, prompt: str, max_length: int = 100, 
                         temperature: float = 0.7) -> str:
        """
        Generate a response for the given prompt.
        
        Args:
            prompt (str): Input prompt
            max_length (int): Maximum length of generated response
            temperature (float): Sampling temperature
            
        Returns:
            str: Generated response
        """
        # Tokenize input
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        
        # Generate response
        with torch.no_grad():
            outputs = self.model.generate(
                inputs["input_ids"],
                max_length=max_length,
                temperature=temperature,
                num_return_sequences=1,
                pad_token_id=self.tokenizer.eos_token_id
            )
        
        # Decode and return response
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the loaded model."""
        return {
            'model_name': self.model_name,
            'device': self.device,
            'vocab_size': self.tokenizer.vocab_size,
            'max_length': self.model.config.max_position_embeddings
        } 