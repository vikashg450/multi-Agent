from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")
tavily = TavilyClient(api_key=api_key) if api_key else None


@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Returns titles, URLs, and snippets."""
    if not tavily:
        return "Error: TAVILY_API_KEY is not set in your .env file."

    try:
        results = tavily.search(query=query, max_results=5)
        out = []

        for r in results.get("results", []):
            title = r.get("title", "No title")
            url = r.get("url", "No URL")
            snippet = r.get("content", "")[:300]
            out.append(f"Title: {title}\nURL: {url}\nSnippet: {snippet}\n")

        if not out:
            return "No search results found."

        return "\n----\n".join(out)
    except Exception as e:
        return f"Search failed: {str(e)}"


@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "aside"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
        return text[:3000] if text else "No readable text found on the page."
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"


if __name__ == "__main__":
    print("[bold green]Testing web_search...[/bold green]")
    search_result = web_search.invoke({"query": "latest AI news"})
    print(search_result)

    print("\n[bold green]Testing scrape_url...[/bold green]")
    scrape_result = scrape_url.invoke({"url": "https://example.com"})
    print(scrape_result)