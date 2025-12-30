"""
Memory Manager for Desktop Agent
"""

import sqlite3
import json
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

class MemoryManager:
    """Manages local memory using SQLite"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.db_path = self.data_dir / "desktop_agent.db"
        self._init_database()
        
        logger.info(f"Memory Manager initialized at {self.data_dir}")
    
    def _init_database(self):
        """Initialize SQLite database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Projects table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Conversations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects (id)
            )
        ''')
        
        # Actions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS actions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                action_type TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'pending',
                approved BOOLEAN,
                executed_at TIMESTAMP,
                result TEXT,
                FOREIGN KEY (project_id) REFERENCES projects (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_project(self, name: str, description: str = "", metadata: Dict = None) -> int:
        """Save or update a project"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Check if project exists
            cursor.execute("SELECT id FROM projects WHERE name = ?", (name,))
            existing = cursor.fetchone()
            
            if existing:
                # Update existing
                cursor.execute('''
                    UPDATE projects 
                    SET description = ?, updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                ''', (description, existing[0]))
                project_id = existing[0]
            else:
                # Insert new
                cursor.execute('''
                    INSERT INTO projects (name, description)
                    VALUES (?, ?)
                ''', (name, description))
                project_id = cursor.lastrowid
            
            conn.commit()
            conn.close()
            
            logger.info(f"Project saved: {name} (ID: {project_id})")
            return project_id
            
        except Exception as e:
            logger.error(f"Failed to save project: {e}")
            raise
    
    def add_conversation(self, project_id: int, role: str, content: str) -> bool:
        """Add conversation message"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO conversations (project_id, role, content)
                VALUES (?, ?, ?)
            ''', (project_id, role, content))
            
            conn.commit()
            conn.close()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to add conversation: {e}")
            return False
    
    def save_action(self, project_id: int, action_type: str, description: str, 
                   status: str = "pending") -> int:
        """Save an action for approval"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO actions (project_id, action_type, description, status)
                VALUES (?, ?, ?, ?)
            ''', (project_id, action_type, description, status))
            
            action_id = cursor.lastrowid
            
            conn.commit()
            conn.close()
            
            logger.info(f"Action saved: {action_type} (ID: {action_id})")
            return action_id
            
        except Exception as e:
            logger.error(f"Failed to save action: {e}")
            raise
    
    def update_action(self, action_id: int, approved: bool = None, 
                     result: str = None, status: str = None) -> bool:
        """Update action status"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            updates = []
            params = []
            
            if approved is not None:
                updates.append("approved = ?")
                params.append(approved)
            
            if result is not None:
                updates.append("result = ?")
                params.append(result)
            
            if status is not None:
                updates.append("status = ?")
                params.append(status)
            
            if updates:
                updates.append("executed_at = CURRENT_TIMESTAMP")
                query = f"UPDATE actions SET {', '.join(updates)} WHERE id = ?"
                params.append(action_id)
                
                cursor.execute(query, params)
            
            conn.commit()
            conn.close()
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to update action: {e}")
            return False
    
    def get_projects(self) -> List[Dict[str, Any]]:
        """Get all projects"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, name, description, created_at, updated_at
                FROM projects
                ORDER BY updated_at DESC
            ''')
            
            projects = []
            for row in cursor.fetchall():
                projects.append(dict(row))
            
            conn.close()
            return projects
            
        except Exception as e:
            logger.error(f"Failed to get projects: {e}")
            return []
    
    def get_conversations(self, project_id: int, limit: int = 50) -> List[Dict[str, Any]]:
        """Get conversations for a project"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT role, content, timestamp
                FROM conversations
                WHERE project_id = ?
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (project_id, limit))
            
            conversations = []
            for row in cursor.fetchall():
                conversations.append(dict(row))
            
            conn.close()
            return conversations[::-1]  # Reverse to show oldest first
            
        except Exception as e:
            logger.error(f"Failed to get conversations: {e}")
            return []
    
    def get_pending_actions(self) -> List[Dict[str, Any]]:
        """Get pending actions awaiting approval"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, project_id, action_type, description, status
                FROM actions
                WHERE status = 'pending'
                ORDER BY id DESC
            ''')
            
            actions = []
            for row in cursor.fetchall():
                actions.append(dict(row))
            
            conn.close()
            return actions
            
        except Exception as e:
            logger.error(f"Failed to get pending actions: {e}")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get memory manager statistics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT COUNT(*) FROM projects")
            project_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM conversations")
            conversation_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM actions WHERE status = 'pending'")
            pending_actions = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                "projects": project_count,
                "conversations": conversation_count,
                "pending_actions": pending_actions,
                "database_path": str(self.db_path),
                "database_size": self.db_path.stat().st_size if self.db_path.exists() else 0
            }
            
        except Exception as e:
            logger.error(f"Failed to get stats: {e}")
            return {}
