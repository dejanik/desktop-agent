"""
Core AI module for Desktop Agent
"""

from .ai_core import AICore, ModelConfig
from .memory_manager import MemoryManager
from .yapping_engine import YappingEngine

__all__ = ["AICore", "ModelConfig", "MemoryManager", "YappingEngine"]
