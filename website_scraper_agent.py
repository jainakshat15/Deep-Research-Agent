import requests
from typing import Dict

from agents import Agent, function_tool, ModelSettings


@function_tool
def scrape_website(url: str) -> Dict[str, str]:
    """
    Fetch the raw HTML content of a web page and return it so an agent
    can extract the most relevant information.
    """
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        content = response.text or ""
        max_chars = 20000
        if len(content) > max_chars:
            content = content[:max_chars]
        return {"url": url, "content": content}
    except Exception as e:
        return {"url": url, "content": "", "error": str(e)}


INSTRUCTIONS = (
    "You are a focused website analysis assistant. You will be given a single URL as input.\n"
    "1. Use the scrape_website tool to fetch the page contents.\n"
    "2. From the returned HTML, identify the MAIN textual content that is relevant to the user's "
    "   research query (ignore navigation, ads, and boilerplate where possible).\n"
    "3. Produce a concise yet information‑dense markdown summary of the page.\n"
    "4. Do NOT output the raw HTML. Only output your natural‑language summary.\n"
)

website_scraper_agent = Agent(
    name="WebsiteScraperAgent",
    instructions=INSTRUCTIONS,
    tools=[scrape_website],
    model="gpt-4o-mini",
    model_settings=ModelSettings(tool_choice="required"),
)
