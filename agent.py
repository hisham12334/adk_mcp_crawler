# ./adk_agent_samples/mcp_agent/agent.py
import os
from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from .prompt import EXA_PROMPT

# Retrieve the Firecrawl API key from environment variable
firecrawl_api_key = os.environ.get("FIRECRAWL_API_KEY")

if not firecrawl_api_key:
    raise ValueError("FIRECRAWL_API_KEY environment variable is required. Please set it in your .env file.")

root_agent = Agent(
    model='gemini-2.0-flash',
    name='web_scraper_agent',  # Updated name to match functionality
    instruction="YOU ARE A SCRAPER AGENT. YOU CAN HELP SCRAPE THE WEB USING FIRECRAWL TOOLS.",
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command='npx',
                    args=[
                        "-y",
                        "firecrawl-mcp",
                    ],
                    env={
                        "FIRECRAWL_API_KEY": firecrawl_api_key  # Fixed variable name
                    }
                ),
            ),
            # You can filter for specific Firecrawl tools if needed:
            # tool_filter=['scrape', 'crawl', 'search']
        )
    ],
)