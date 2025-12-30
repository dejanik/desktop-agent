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

def test_dictation_control():
    """Test dictation start/stop"""
    agent = DesktopAgent()
    start_result = agent.start_dictation()
    assert "status" in start_result
    
    # Note: Actual dictation would require audio hardware
