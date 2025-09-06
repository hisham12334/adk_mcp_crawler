# MCP Web Scraper Agent

A web scraping agent built with Google ADK that uses Firecrawl MCP tools for efficient web data extraction.

## Features

- Web page scraping with clean content extraction
- Website crawling for structured data gathering
- Search functionality across web resources
- Built-in rate limiting and ethical scraping practices

## Setup

1. Clone the repository:
```bash
git clone <your-repo-url>
cd mcp_project
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
- `GOOGLE_API_KEY`: Your Google API key for Gemini
- `FIRECRAWL_API_KEY`: Your Firecrawl API key

## Usage

```python
from mcp_project.agent import root_agent

# The agent is ready to use with Firecrawl MCP tools
# It can scrape, crawl, and search web content
```

## Environment Variables

- `GOOGLE_API_KEY`: Required for Google Gemini model access
- `FIRECRAWL_API_KEY`: Required for Firecrawl web scraping functionality

## Security

- Never commit your `.env` file
- Keep your API keys secure
- Follow ethical scraping practices

## License

MIT License