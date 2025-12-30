"""
AI Core Engine for Desktop Agent
Handles StarCoder2 and DeepSeek models
"""

import torch
import json
import logging
from pathlib import Path
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from datetime import datetime

logger = logging.getLogger(__name__)

@dataclass
class ModelConfig:
    """AI model configuration"""
    name: str
    path: str
    device: str = "cpu"
    context_size: int = 4096
    quantized: bool = True
    max_tokens: int = 1024
    temperature: float = 0.7

class AICore:
    """Main AI engine for Desktop Agent"""
    
    def __init__(self, models_dir: str = "models"):
        self.models_dir = Path(models_dir)
        self.models_dir.mkdir(parents=True, exist_ok=True)
        
        # Model configurations
        self.model_configs = {
            "starcoder2": ModelConfig(
                name="StarCoder2-3B",
                path=str(self.models_dir / "starcoder2"),
                device="cpu",
                context_size=8192,
                max_tokens=2048
            ),
            "deepseek": ModelConfig(
                name="DeepSeek-Coder-1.3B",
                path=str(self.models_dir / "deepseek"),
                device="cpu",
                context_size=2048,
                max_tokens=1024
            )
        }
        
        # Loaded models
        self.loaded_models = {}
        self.current_model = "deepseek"
        
        # Conversation history
        self.conversation_history = []
        self.context_window = 10  # Keep last 10 messages
        
        logger.info("AI Core initialized with models directory: %s", self.models_dir)
    
    def load_model(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Load an AI model"""
        try:
            if model_name in self.loaded_models:
                logger.debug("Model %s already loaded", model_name)
                return self.loaded_models[model_name]
            
            config = self.model_configs.get(model_name)
            if not config:
                logger.error("Unknown model: %s", model_name)
                return None
            
            logger.info("Loading model: %s", model_name)
            
            # Check if model files exist
            model_path = Path(config.path)
            if not model_path.exists():
                logger.warning("Model directory does not exist: %s", config.path)
                # In production, this would download the model
                model_path.mkdir(parents=True, exist_ok=True)
            
            # Simulate model loading (in production, load actual model)
            model = {
                "config": config,
                "loaded": True,
                "type": model_name,
                "loaded_at": datetime.now().isoformat()
            }
            
            self.loaded_models[model_name] = model
            logger.info("Model %s loaded successfully", model_name)
            return model
            
        except Exception as e:
            logger.error("Failed to load model %s: %s", model_name, str(e))
            return None
    
    def generate_response(self, prompt: str, model_name: str = None, **kwargs) -> str:
        """Generate AI response"""
        try:
            model_to_use = model_name or self.current_model
            model = self.load_model(model_to_use)
            
            if not model:
                return "Error: Could not load AI model."
            
            # Prepare context from conversation history
            context = self._prepare_context(prompt)
            
            # Generate response (simulated for now)
            response = self._simulate_ai_response(context, model_to_use)
            
            # Update conversation history
            self._update_conversation_history(prompt, response)
            
            return response
            
        except Exception as e:
            logger.error("Error generating response: %s", str(e))
            return f"I encountered an error: {str(e)}"
    
    def _prepare_context(self, prompt: str) -> str:
        """Prepare context from conversation history"""
        if not self.conversation_history:
            return prompt
        
        # Build context from last N messages
        context_parts = []
        for msg in self.conversation_history[-self.context_window:]:
            role = "Human" if msg["role"] == "user" else "Assistant"
            context_parts.append(f"{role}: {msg['content']}")
        
        context_parts.append(f"Human: {prompt}")
        return "\n".join(context_parts)
    
    def _simulate_ai_response(self, context: str, model_name: str) -> str:
        """Simulate AI response (replace with actual model in production)"""
        responses = {
            "greeting": [
                "Hello! I'm Desktop Agent, your offline AI assistant.",
                "Hi there! How can I help you today?",
                "Greetings! I'm ready to assist with your tasks."
            ],
            "help": [
                "I can help with: AI chat, Persian dictation, file operations, and Excel processing.",
                "Available features: Text generation, speech-to-text, file management, data analysis.",
                "I support: Conversation, dictation, file tools, and spreadsheet operations."
            ],
            "default": [
                "I understand your request. As an offline AI, I can process it locally.",
                "I'll help you with that. All processing happens on your machine.",
                "Processing your request offline for maximum privacy and security."
            ]
        }
        
        # Simple keyword matching
        context_lower = context.lower()
        
        if any(word in context_lower for word in ['hello', 'hi', 'hey']):
            import random
            return random.choice(responses["greeting"])
        elif any(word in context_lower for word in ['help', 'what can you do', 'features']):
            import random
            return random.choice(responses["help"])
        elif any(word in context_lower for word in ['file', 'folder', 'directory']):
            return "I can help with file operations. Would you like to create, delete, or manage files?"
        elif any(word in context_lower for word in ['excel', 'spreadsheet', 'data']):
            return "I can assist with Excel file operations including reading, writing, and analysis."
        elif any(word in context_lower for word in ['persian', 'farsi', 'dictation', 'speech']):
            return "Persian dictation is available. Click the microphone button to start speaking."
        
        import random
        return random.choice(responses["default"])
    
    def _update_conversation_history(self, prompt: str, response: str):
        """Update conversation history"""
        self.conversation_history.append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now().isoformat()
        })
        self.conversation_history.append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now().isoformat()
        })
        
        # Trim history if too long
        if len(self.conversation_history) > self.context_window * 2:
            self.conversation_history = self.conversation_history[-(self.context_window * 2):]
    
    def analyze_for_actions(self, user_input: str) -> List[Dict[str, Any]]:
        """Analyze user input for potential actions"""
        actions = []
        requires_approval = False
        
        # Check for file operations
        file_keywords = ['create file', 'delete file', 'rename', 'move', 'copy', 'zip', 'unzip']
        if any(keyword in user_input.lower() for keyword in file_keywords):
            actions.append({
                "type": "file_operation",
                "description": "File system operation detected",
                "requires_approval": True,
                "priority": "medium"
            })
            requires_approval = True
        
        # Check for Excel operations
        excel_keywords = ['excel', 'spreadsheet', 'xlsx', 'csv', 'pandas']
        if any(keyword in user_input.lower() for keyword in excel_keywords):
            actions.append({
                "type": "excel_operation",
                "description": "Excel file operation detected",
                "requires_approval": True,
                "priority": "medium"
            })
            requires_approval = True
        
        # Check for internet requests
        internet_keywords = ['search', 'browse', 'download', 'internet', 'online']
        if any(keyword in user_input.lower() for keyword in internet_keywords):
            actions.append({
                "type": "internet_access",
                "description": "Internet access requested",
                "requires_approval": True,
                "priority": "high"
            })
            requires_approval = True
        
        return actions, requires_approval
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        logger.info("Conversation history cleared")
    
    def get_stats(self) -> Dict[str, Any]:
        """Get AI core statistics"""
        return {
            "loaded_models": list(self.loaded_models.keys()),
            "current_model": self.current_model,
            "conversation_count": len(self.conversation_history) // 2,
            "models_directory": str(self.models_dir),
            "context_window": self.context_window
        }
