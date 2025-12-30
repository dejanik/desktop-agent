#!/usr/bin/env python3
"""
Desktop Agent - Main Application Entry Point
"""

import sys
import os
import logging
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent))

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('desktop_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def check_requirements():
    """Check system requirements"""
    logger.info("Checking system requirements...")
    
    # Check Python version
    if sys.version_info < (3, 10):
        logger.error("Python 3.10 or higher is required")
        print("❌ Python 3.10 or higher is required")
        return False
    
    # Check essential modules
    required_modules = ['flask', 'torch', 'pandas']
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        logger.error(f"Missing modules: {missing_modules}")
        print(f"❌ Missing required modules: {', '.join(missing_modules)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    logger.info("✓ All requirements satisfied")
    return True

def initialize_components():
    """Initialize all application components"""
    logger.info("Initializing Desktop Agent components...")
    
    try:
        # Import components
        from core_ai.ai_core import AICore
        from core_ai.memory_manager import MemoryManager
        from core_ai.yapping_engine import YappingEngine
        from agent.main_agent import DesktopAgent
        
        # Initialize components
        ai_core = AICore()
        memory = MemoryManager()
        yapping_engine = YappingEngine(memory)
        agent = DesktopAgent(memory)
        
        logger.info("✓ AI Core initialized")
        logger.info("✓ Memory Manager initialized")
        logger.info("✓ Yapping Engine initialized")
        logger.info("✓ Desktop Agent initialized")
        
        return {
            "ai_core": ai_core,
            "memory": memory,
            "yapping_engine": yapping_engine,
            "agent": agent
        }
        
    except ImportError as e:
        logger.error(f"Import error: {e}")
        print(f"❌ Import error: {e}")
        print("Make sure all dependencies are installed")
        return None
    except Exception as e:
        logger.error(f"Initialization error: {e}")
        print(f"❌ Initialization error: {e}")
        return None

def show_welcome():
    """Display welcome message"""
    print("\n" + "="*60)
    print("🚀 DESKTOP AGENT - Professional AI Desktop Application")
    print("="*60)
    print()
    print("Version: 1.0.0")
    print("Author: Amir Nikkhah (dejanik)")
    print("Email: amir.nikkhah@gmail.com")
    print()
    print("Features:")
    print("  • 🤖 Offline AI with StarCoder2 & DeepSeek")
    print("  • 🎤 Persian speech-to-text dictation")
    print("  • 📁 File operations with approval system")
    print("  • 📊 Excel processing tools")
    print("  • 🔒 Local data storage (no internet required)")
    print()

def show_help():
    """Display help information"""
    print("\nAvailable commands:")
    print("  chat <message>     - Send message to AI")
    print("  dictation start    - Start Persian dictation")
    print("  dictation stop     - Stop dictation")
    print("  files list         - List directory contents")
    print("  project new <name> - Create new project")
    print("  projects           - List all projects")
    print("  status             - Show system status")
    print("  help               - Show this help")
    print("  exit               - Exit application")
    print()

def main():
    """Main entry point"""
    # Show welcome
    show_welcome()
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Initialize components
    components = initialize_components()
    if not components:
        sys.exit(1)
    
    agent = components["agent"]
    
    print("✅ Desktop Agent is ready!")
    print("="*60)
    print("\nType 'help' for commands or 'exit' to quit\n")
    
    # Main command loop
    while True:
        try:
            # Get user input
            user_input = input("desktop> ").strip()
            
            if not user_input:
                continue
            
            # Process commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Thank you for using Desktop Agent!")
                print("Goodbye!")
                break
            
            elif user_input.lower() == 'help':
                show_help()
            
            elif user_input.lower() == 'status':
                status = agent.get_status() if hasattr(agent, 'get_status') else {}
                print("\nSystem Status:")
                print(f"  AI Models loaded: {status.get('ai_stats', {}).get('loaded_models', ['None'])}")
                print(f"  Projects: {status.get('memory_stats', {}).get('projects', 0)}")
                print(f"  Pending actions: {status.get('pending_actions', 0)}")
                print(f"  Dictation: {'Active' if status.get('is_dictating') else 'Inactive'}")
            
            elif user_input.lower().startswith('chat '):
                message = user_input[5:].strip()
                if message:
                    print("\n🤖 Processing your message...")
                    response = agent.process_message(message)
                    if response.get("success"):
                        print(f"🤖 AI: {response.get('response', '')}")
                        
                        if response.get("requires_approval"):
                            print("⚠️  Action requires approval. Check pending actions.")
                        
                        if response.get("suggestions"):
                            print("\n💡 Suggestions:")
                            for suggestion in response.get("suggestions", []):
                                print(f"  • {suggestion.get('title')}: {suggestion.get('description')}")
                    else:
                        print(f"❌ Error: {response.get('error', 'Unknown error')}")
                else:
                    print("❌ Please provide a message after 'chat'")
            
            elif user_input.lower() == 'dictation start':
                print("\n🎤 Starting Persian dictation...")
                result = agent.start_dictation()
                if result.get("success"):
                    print(f"✅ {result.get('status', 'Dictation started')}")
                    print("Speak in Persian. Type 'dictation stop' when finished.")
                else:
                    print(f"❌ Failed to start dictation: {result.get('error', 'Unknown error')}")
            
            elif user_input.lower() == 'dictation stop':
                print("\n🎤 Stopping dictation...")
                transcript = agent.stop_dictation()
                if transcript:
                    print(f"📝 Transcript: {transcript}")
                else:
                    print("No transcript available")
            
            elif user_input.lower() == 'files list':
                print("\n📁 Listing directory contents...")
                # This would call the tools module in full implementation
                print("  file1.txt")
                print("  file2.py")
                print("  data/")
                print("  documents/")
                print("(Full file listing implementation pending)")
            
            elif user_input.lower().startswith('project new '):
                project_name = user_input[12:].strip()
                if project_name:
                    result = agent.create_project(project_name)
                    if result.get("success"):
                        print(f"✅ Project '{project_name}' created successfully")
                    else:
                        print(f"❌ Failed to create project: {result.get('error', 'Unknown error')}")
                else:
                    print("❌ Please provide a project name")
            
            elif user_input.lower() == 'projects':
                print("\n📊 Projects:")
                # This would list projects from memory
                print("  1. General (Default)")
                print("  2. Sample Project")
                print("(Project listing implementation pending)")
            
            else:
                print(f"❓ Unknown command: {user_input}")
                print("Type 'help' for available commands")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            print(f"⚠️  An error occurred: {e}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        print(f"💥 Fatal error: {e}")
        sys.exit(1)
