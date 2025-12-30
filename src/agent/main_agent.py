"""
Main Desktop Agent orchestrator
"""

import logging
import threading
import time
from typing import Dict, Any, Optional
from datetime import datetime

from ..core_ai.ai_core import AICore
from ..core_ai.memory_manager import MemoryManager
from .dictation import PersianDictation
from .tools import SystemTools

logger = logging.getLogger(__name__)

class DesktopAgent:
    """Main Desktop Agent class"""
    
    def __init__(self, memory_manager: Optional[MemoryManager] = None):
        self.memory = memory_manager or MemoryManager()
        self.ai_core = AICore()
        self.dictation = PersianDictation()
        self.tools = SystemTools()
        
        # State management
        self.current_project_id = None
        self.pending_actions = {}
        self.is_dictating = False
        self.is_processing = False
        
        # Initialize with default project
        self._init_default_project()
        
        logger.info("Desktop Agent initialized")
    
    def _init_default_project(self):
        """Initialize default project"""
        try:
            default_id = self.memory.save_project(
                name="General",
                description="General conversations and tasks",
                metadata={"type": "default", "created_by": "system"}
            )
            self.current_project_id = default_id
            logger.info("Default project initialized with ID: %s", default_id)
        except Exception as e:
            logger.error("Failed to initialize default project: %s", e)
            self.current_project_id = None
    
    def process_message(self, message: str, user_id: str = "default") -> Dict[str, Any]:
        """Process user message and return response"""
        logger.info("Processing message from user %s: %s", user_id, message[:100])
        
        if self.is_processing:
            return {
                "error": "Agent is currently processing another request",
                "suggestion": "Please wait a moment"
            }
        
        self.is_processing = True
        
        try:
            # Add to conversation history
            if self.current_project_id:
                self.memory.add_conversation(
                    self.current_project_id,
                    "user",
                    message
                )
            
            # Analyze for actions
            actions, requires_approval = self.ai_core.analyze_for_actions(message)
            
            # Generate AI response
            ai_response = self.ai_core.generate_response(message)
            
            # Save AI response to memory
            if self.current_project_id:
                self.memory.add_conversation(
                    self.current_project_id,
                    "assistant",
                    ai_response
                )
            
            # Create action entries if needed
            action_ids = []
            if requires_approval and actions:
                for action in actions:
                    action_id = self.memory.save_action(
                        self.current_project_id,
                        action["type"],
                        action["description"],
                        status="pending"
                    )
                    action["id"] = action_id
                    self.pending_actions[action_id] = action
                    action_ids.append(action_id)
            
            # Generate suggestions if no approval needed
            suggestions = []
            if not requires_approval:
                suggestions = self._generate_suggestions(message)
            
            response = {
                "success": True,
                "response": ai_response,
                "suggestions": suggestions,
                "actions": actions,
                "requires_approval": requires_approval,
                "action_ids": action_ids,
                "timestamp": datetime.now().isoformat()
            }
            
            return response
            
        except Exception as e:
            logger.error("Error processing message: %s", str(e))
            return {
                "error": str(e),
                "success": False,
                "response": "I encountered an error processing your request."
            }
        finally:
            self.is_processing = False
    
    def _generate_suggestions(self, context: str) -> list:
        """Generate suggestions based on context"""
        suggestions = []
        context_lower = context.lower()
        
        if any(word in context_lower for word in ['file', 'folder', 'directory']):
            suggestions.append({
                "type": "file_management",
                "title": "File Organization",
                "description": "Organize files or create backups",
                "action": "organize_files"
            })
        
        if any(word in context_lower for word in ['excel', 'data', 'spreadsheet']):
            suggestions.append({
                "type": "data_processing",
                "title": "Data Analysis",
                "description": "Analyze or process spreadsheet data",
                "action": "analyze_data"
            })
        
        if any(word in context_lower for word in ['persian', 'farsi', 'speech']):
            suggestions.append({
                "type": "dictation",
                "title": "Persian Dictation",
                "description": "Convert speech to text",
                "action": "start_dictation"
            })
        
        # Add general suggestions
        if not suggestions:
            suggestions = [
                {
                    "type": "automation",
                    "title": "Task Automation",
                    "description": "Automate repetitive tasks",
                    "action": "automate_task"
                },
                {
                    "type": "project",
                    "title": "Project Setup",
                    "description": "Create or organize a project",
                    "action": "setup_project"
                }
            ]
        
        return suggestions
    
    def start_dictation(self) -> Dict[str, Any]:
        """Start Persian dictation"""
        if self.is_dictating:
            return {"status": "already_dictating", "success": False}
        
        try:
            self.is_dictating = True
            result = self.dictation.start()
            
            # Start monitoring thread
            dictation_thread = threading.Thread(
                target=self._dictation_monitor,
                daemon=True
            )
            dictation_thread.start()
            
            return {
                "success": True,
                "status": "started",
                "result": result,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error("Failed to start dictation: %s", e)
            self.is_dictating = False
            return {
                "success": False,
                "error": str(e),
                "status": "failed"
            }
    
    def _dictation_monitor(self):
        """Monitor dictation and update status"""
        while self.is_dictating:
            time.sleep(1)
            # In production, this would update UI with partial transcripts
    
    def stop_dictation(self) -> str:
        """Stop dictation and get transcript"""
        if not self.is_dictating:
            return ""
        
        try:
            self.is_dictating = False
            transcript = self.dictation.stop()
            
            # Save transcript if there's content
            if transcript.strip() and self.current_project_id:
                self.memory.add_conversation(
                    self.current_project_id,
                    "dictation",
                    f"[Dictation] {transcript}"
                )
            
            return transcript
            
        except Exception as e:
            logger.error("Error stopping dictation: %s", e)
            return ""
    
    def execute_approved_action(self, action_id: int, approved: bool = True) -> Dict[str, Any]:
        """Execute an approved action"""
        action = self.pending_actions.get(action_id)
        if not action:
            return {"error": "Action not found", "success": False}
        
        try:
            result = None
            status = "approved" if approved else "rejected"
            
            if approved:
                # Execute based on action type
                action_type = action["type"]
                
                if action_type == "file_operation":
                    result = self.tools.perform_file_operation(action["description"])
                elif action_type == "excel_operation":
                    result = self.tools.perform_excel_operation(action["description"])
                elif action_type == "internet_access":
                    result = {"message": "Internet access granted for 5 minutes"}
                    self.tools.set_internet_access(True, 300)
                else:
                    result = {"message": f"Action {action_type} executed"}
            
            # Update action in memory
            import json
            self.memory.update_action(
                action_id,
                approved=approved,
                result=json.dumps(result) if result else None,
                status=status
            )
            
            # Remove from pending
            if action_id in self.pending_actions:
                del self.pending_actions[action_id]
            
            return {
                "success": True,
                "action_id": action_id,
                "result": result,
                "status": status,
                "executed_at": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error("Error executing action %s: %s", action_id, e)
            return {
                "success": False,
                "error": str(e),
                "action_id": action_id
            }
    
    def get_status(self) -> Dict[str, Any]:
        """Get agent status"""
        return {
            "is_dictating": self.is_dictating,
            "is_processing": self.is_processing,
            "current_project": self.current_project_id,
            "pending_actions": len(self.pending_actions),
            "ai_stats": self.ai_core.get_stats(),
            "memory_stats": self.memory.get_stats() if hasattr(self.memory, 'get_stats') else {}
        }
    
    def create_project(self, name: str, description: str = "") -> Dict[str, Any]:
        """Create a new project"""
        try:
            project_id = self.memory.save_project(name, description)
            self.current_project_id = project_id
            
            return {
                "success": True,
                "project_id": project_id,
                "name": name,
                "message": f"Project '{name}' created successfully"
            }
            
        except Exception as e:
            logger.error("Failed to create project: %s", e)
            return {
                "success": False,
                "error": str(e)
            }
