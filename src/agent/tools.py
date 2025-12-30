"""
System Tools Module for Desktop Agent
"""

import os
import shutil
import zipfile
from pathlib import Path
from typing import Dict, Any, Optional
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class SystemTools:
    """System tools for file operations, Excel, and internet control"""
    
    def __init__(self):
        self.internet_allowed = False
        self.internet_expiry = None
        self.allowed_extensions = {
            '.txt', '.py', '.json', '.csv', '.xlsx', '.xls',
            '.md', '.html', '.css', '.js', '.zip', '.pdf'
        }
        
        logger.info("System Tools initialized")
    
    def perform_file_operation(self, description: str) -> Dict[str, Any]:
        """Perform file operation based on description"""
        try:
            desc_lower = description.lower()
            
            if 'create' in desc_lower and 'file' in desc_lower:
                return self._create_file(description)
            elif 'delete' in desc_lower and 'file' in desc_lower:
                return self._delete_file(description)
            elif 'copy' in desc_lower:
                return self._copy_file(description)
            elif 'move' in desc_lower or 'rename' in desc_lower:
                return self._move_file(description)
            elif 'list' in desc_lower and ('file' in desc_lower or 'directory' in desc_lower):
                return self._list_directory(description)
            elif 'zip' in desc_lower:
                return self._zip_operation(description)
            else:
                return {"error": f"Unsupported operation: {description}"}
                
        except Exception as e:
            logger.error(f"File operation failed: {e}")
            return {"error": str(e)}
    
    def _create_file(self, description: str) -> Dict[str, Any]:
        """Create a new file"""
        try:
            # Extract filename from description
            words = description.split()
            filename = "new_file.txt"
            
            for i, word in enumerate(words):
                if word.lower() in ['file', 'named', 'called'] and i + 1 < len(words):
                    filename = words[i + 1]
                    if not any(filename.endswith(ext) for ext in self.allowed_extensions):
                        filename += ".txt"
                    break
            
            filepath = Path.cwd() / filename
            
            # Create file with basic content
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# File created by Desktop Agent\n")
                f.write(f"# Created: {datetime.now().isoformat()}\n")
                f.write(f"# Description: {description}\n\n")
            
            return {
                "success": True,
                "operation": "create_file",
                "filename": filename,
                "path": str(filepath.absolute()),
                "size": filepath.stat().st_size
            }
            
        except Exception as e:
            return {"error": f"Failed to create file: {str(e)}"}
    
    def _delete_file(self, description: str) -> Dict[str, Any]:
        """Delete a file with safety checks"""
        try:
            words = description.split()
            filename = None
            
            for i, word in enumerate(words):
                if word.lower() in ['file', 'named', 'called'] and i + 1 < len(words):
                    filename = words[i + 1]
                    break
            
            if not filename:
                return {"error": "Could not determine filename"}
            
            filepath = Path.cwd() / filename
            
            if not filepath.exists():
                return {"error": f"File not found: {filename}"}
            
            # Check extension
            if filepath.suffix not in self.allowed_extensions:
                return {"error": f"Cannot delete files with extension: {filepath.suffix}"}
            
            # Create backup
            backup_dir = Path.cwd() / ".desktop_agent_backups"
            backup_dir.mkdir(exist_ok=True)
            backup_file = backup_dir / f"{filename}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            shutil.copy2(filepath, backup_file)
            
            # Delete file
            filepath.unlink()
            
            return {
                "success": True,
                "operation": "delete_file",
                "filename": filename,
                "backup_created": str(backup_file.absolute())
            }
            
        except Exception as e:
            return {"error": f"Failed to delete file: {str(e)}"}
    
    def _copy_file(self, description: str) -> Dict[str, Any]:
        """Copy a file"""
        try:
            # Simplified implementation
            return {
                "success": True,
                "operation": "copy_file",
                "message": "File copy functionality",
                "note": "Full implementation pending"
            }
        except Exception as e:
            return {"error": str(e)}
    
    def _move_file(self, description: str) -> Dict[str, Any]:
        """Move or rename a file"""
        try:
            # Simplified implementation
            return {
                "success": True,
                "operation": "move_file",
                "message": "File move/rename functionality",
                "note": "Full implementation pending"
            }
        except Exception as e:
            return {"error": str(e)}
    
    def _list_directory(self, description: str) -> Dict[str, Any]:
        """List directory contents"""
        try:
            path = Path.cwd()
            
            files = []
            directories = []
            
            for item in path.iterdir():
                if item.is_file():
                    files.append({
                        "name": item.name,
                        "size": item.stat().st_size,
                        "modified": datetime.fromtimestamp(item.stat().st_mtime).isoformat()
                    })
                elif item.is_dir():
                    directories.append(item.name)
            
            return {
                "success": True,
                "operation": "list_directory",
                "path": str(path.absolute()),
                "files": files,
                "directories": directories,
                "total_files": len(files),
                "total_directories": len(directories)
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    def _zip_operation(self, description: str) -> Dict[str, Any]:
        """Perform zip/unzip operation"""
        try:
            return {
                "success": True,
                "operation": "zip_operation",
                "message": "ZIP functionality",
                "note": "Full implementation pending"
            }
        except Exception as e:
            return {"error": str(e)}
    
    def perform_excel_operation(self, description: str) -> Dict[str, Any]:
        """Perform Excel operation"""
        try:
            return {
                "success": True,
                "operation": "excel_operation",
                "message": "Excel processing functionality",
                "note": "Full implementation pending (requires pandas/openpyxl)"
            }
        except Exception as e:
            return {"error": str(e)}
    
    def set_internet_access(self, allowed: bool, duration: int = 300) -> Dict[str, Any]:
        """Control internet access"""
        self.internet_allowed = allowed
        
        if allowed:
            self.internet_expiry = datetime.now() + timedelta(seconds=duration)
            logger.info(f"Internet access granted for {duration} seconds")
        else:
            self.internet_expiry = None
            logger.info("Internet access revoked")
        
        return {
            "internet_allowed": allowed,
            "expires_at": self.internet_expiry.isoformat() if self.internet_expiry else None,
            "duration": duration if allowed else 0
        }
    
    def check_internet_access(self) -> bool:
        """Check if internet is currently allowed"""
        if not self.internet_allowed:
            return False
        
        if self.internet_expiry and datetime.now() > self.internet_expiry:
            self.internet_allowed = False
            self.internet_expiry = None
            logger.info("Internet access expired")
            return False
        
        return True
