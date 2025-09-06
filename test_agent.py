"""
Basic tests for the MCP Web Scraper Agent
"""
import os
import pytest
from unittest.mock import patch, MagicMock

def test_agent_import():
    """Test that the agent can be imported without errors when env vars are set"""
    with patch.dict(os.environ, {'FIRECRAWL_API_KEY': 'test_key', 'GOOGLE_API_KEY': 'test_key'}):
        try:
            from mcp_project.agent import root_agent
            assert root_agent is not None
            assert root_agent.name == 'web_scraper_agent'
        except ImportError as e:
            pytest.skip(f"Skipping test due to missing dependencies: {e}")

def test_missing_api_key():
    """Test that missing API key raises appropriate error"""
    with patch.dict(os.environ, {}, clear=True):
        with pytest.raises(ValueError, match="FIRECRAWL_API_KEY environment variable is required"):
            from mcp_project.agent import root_agent

def test_prompt_import():
    """Test that prompt can be imported"""
    from mcp_project.prompt import EXA_PROMPT
    assert isinstance(EXA_PROMPT, str)
    assert len(EXA_PROMPT) > 0

if __name__ == "__main__":
    pytest.main([__file__])