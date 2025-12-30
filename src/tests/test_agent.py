"""
Tests for Desktop Agent
"""

import pytest
from src.agent.main_agent import DesktopAgent

def test_agent_initialization():
    """Test that agent initializes correctly"""
    agent = DesktopAgent()
    assert agent is not None
    assert hasattr(agent, 'process_message')

def test_process_message():
    """Test message processing"""
    agent = DesktopAgent()
    response = agent.process_message("Hello")
    assert "response" in response
    assert isinstance(response["response"], str)

def test_agent_status():
    """Test agent status"""
    agent = DesktopAgent()
    status = agent.get_status()
    assert isinstance(status, dict)
    assert "is_dictating" in status
