"""
Yapping Engine for project suggestions
"""

import logging
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class YappingEngine:
    """Engine for generating project suggestions"""
    
    def __init__(self, memory_manager):
        self.memory = memory_manager
        self.project_context = {}
    
    def analyze_project(self, project_path: str = None) -> List[Dict[str, Any]]:
        """Analyze project structure and provide suggestions"""
        suggestions = []
        
        try:
            if not project_path:
                project_path = Path.cwd()
            else:
                project_path = Path(project_path)
            
            if not project_path.exists():
                return suggestions
            
            # Check for large files
            large_files = []
            for file in project_path.rglob("*"):
                if file.is_file():
                    try:
                        size_mb = file.stat().st_size / (1024 * 1024)
                        if size_mb > 10:  # Files larger than 10MB
                            large_files.append({
                                "name": file.name,
                                "size_mb": round(size_mb, 2),
                                "path": str(file.relative_to(project_path))
                            })
                    except:
                        pass
            
            if large_files:
                suggestions.append({
                    "type": "performance",
                    "priority": "medium",
                    "title": "Large Files Detected",
                    "description": f"Found {len(large_files)} files larger than 10MB",
                    "action": "review_large_files",
                    "data": large_files[:5]  # Show only first 5
                })
            
            # Check for common project files
            required_files = ['README.md', 'requirements.txt', '.gitignore']
            missing_files = []
            
            for req_file in required_files:
                if not (project_path / req_file).exists():
                    missing_files.append(req_file)
            
            if missing_files:
                suggestions.append({
                    "type": "structure",
                    "priority": "low",
                    "title": "Missing Project Files",
                    "description": f"Missing: {', '.join(missing_files)}",
                    "action": "add_missing_files"
                })
            
            # Check Python files for TODOs
            todo_count = 0
            for file in project_path.rglob("*.py"):
                try:
                    with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read().lower()
                        todo_count += content.count('todo')
                        todo_count += content.count('fixme')
                except:
                    pass
            
            if todo_count > 0:
                suggestions.append({
                    "type": "tasks",
                    "priority": "medium",
                    "title": "Pending TODOs/FIXMEs",
                    "description": f"Found {todo_count} TODO/FIXME comments",
                    "action": "review_todos"
                })
            
            return suggestions[:10]  # Limit to 10 suggestions
            
        except Exception as e:
            logger.error(f"Project analysis failed: {e}")
            return []
    
    def generate_suggestions(self, context: str) -> List[Dict[str, Any]]:
        """Generate suggestions based on context"""
        suggestions = []
        context_lower = context.lower()
        
        if any(word in context_lower for word in ['file', 'folder', 'directory']):
            suggestions.append({
                "type": "file_management",
                "title": "File Organization",
                "description": "Organize files into logical directories",
                "action": "organize_files"
            })
        
        if any(word in context_lower for word in ['data', 'analyze', 'process']):
            suggestions.append({
                "type": "data_processing",
                "title": "Data Analysis",
                "description": "Process and analyze data files",
                "action": "analyze_data"
            })
        
        if any(word in context_lower for word in ['code', 'program', 'develop']):
            suggestions.append({
                "type": "development",
                "title": "Code Review",
                "description": "Review and improve code structure",
                "action": "review_code"
            })
        
        if any(word in context_lower for word in ['persian', 'farsi', 'dictation']):
            suggestions.append({
                "type": "dictation",
                "title": "Persian Text Processing",
                "description": "Process Persian text or dictation",
                "action": "process_persian"
            })
        
        # Add general suggestions if none matched
        if not suggestions:
            suggestions = [
                {
                    "type": "automation",
                    "title": "Task Automation",
                    "description": "Automate repetitive tasks",
                    "action": "automate_tasks"
                },
                {
                    "type": "documentation",
                    "title": "Documentation",
                    "description": "Create or improve documentation",
                    "action": "improve_docs"
                },
                {
                    "type": "testing",
                    "title": "Testing",
                    "description": "Add or improve tests",
                    "action": "add_tests"
                }
            ]
        
        return suggestions
    
    def create_project_plan(self, project_name: str, description: str) -> Dict[str, Any]:
        """Create a project development plan"""
        plan = {
            "project_name": project_name,
            "description": description,
            "created_at": datetime.now().isoformat(),
            "phases": [
                {
                    "phase": 1,
                    "name": "Setup & Planning",
                    "tasks": [
                        "Define project requirements",
                        "Set up development environment",
                        "Create project structure"
                    ],
                    "estimated_duration": "1 week"
                },
                {
                    "phase": 2,
                    "name": "Core Development",
                    "tasks": [
                        "Implement main features",
                        "Write core functionality",
                        "Set up database"
                    ],
                    "estimated_duration": "2-3 weeks"
                },
                {
                    "phase": 3,
                    "name": "Testing & Refinement",
                    "tasks": [
                        "Write unit tests",
                        "Fix bugs and issues",
                        "Optimize performance"
                    ],
                    "estimated_duration": "1-2 weeks"
                },
                {
                    "phase": 4,
                    "name": "Deployment & Documentation",
                    "tasks": [
                        "Create user documentation",
                        "Prepare for deployment",
                        "Final testing"
                    ],
                    "estimated_duration": "1 week"
                }
            ],
            "total_estimated_duration": "5-7 weeks",
            "resources_needed": ["Python 3.10+", "SQLite", "Required dependencies"]
        }
        
        return plan
