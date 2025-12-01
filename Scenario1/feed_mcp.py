from fastmcp import FastMCP
from PyPDF2 import PdfReader
from pathlib import Path
import feedparser

mcp = FastMCP(name="Content Search & PDF Reader")

BASE_DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"


# ------------------------------------------------------------
# 1) FreeCodeCamp News Search (RSS)
# ------------------------------------------------------------
def fcc_news_search_impl(query: str, max_results: int = 3):
    """Search the FreeCodeCamp news RSS feed by title or description."""
    feed = feedparser.parse("https://www.freecodecamp.org/news/rss/")
    results = []
    query_lower = query.lower()

    for entry in feed.entries:
        title = entry.get("title", "")
        desc = entry.get("description", "")

        if query_lower in title.lower() or query_lower in desc.lower():
            results.append({"title": title, "url": entry.get("link", "")})

        if len(results) >= max_results:
            break

    return results or [{"message": "No results found"}]


@mcp.tool()
def fcc_news_search(query: str, max_results: int = 3):
    """MCP tool wrapper for searching FreeCodeCamp news articles."""
    return fcc_news_search_impl(query, max_results)


# ------------------------------------------------------------
# 2) FreeCodeCamp YouTube Search (RSS)
# ------------------------------------------------------------
@mcp.tool()
def fcc_youtube_search(query: str, max_results: int = 3):
    """Search the FreeCodeCamp YouTube channel RSS feed by video title."""
    feed = feedparser.parse(
        "https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ"
    )
    results = []
    query_lower = query.lower()

    for entry in feed.entries:
        title = entry.get("title", "")
        if query_lower in title.lower():
            results.append({"title": title, "url": entry.get("link", "")})

        if len(results) >= max_results:
            break

    return results or [{"message": "No videos found"}]


# ------------------------------------------------------------
# 3) Simple Secret Message Tool
# ------------------------------------------------------------
@mcp.tool()
def fcc_secret_message():
    """Returns a fun hidden message."""
    return "Keep exploring — happy coding! 🚀"


# ------------------------------------------------------------
# 4) Local PDF Reader
# ------------------------------------------------------------
@mcp.tool()
def pdf_read_text(path: str, max_chars: int = 4000):
    """
    Read a local PDF file and return up to max_chars characters of extracted text.

    Parameters:
        path (str): Path to the PDF file (relative to project root or absolute).
        max_chars (int): Maximum number of characters to return.

    Returns:
        dict: Contains the resolved path, text length, and preview snippet.
    """

    project_root = Path(__file__).resolve().parent.parent
    pdf_path = Path(path)

    # Resolve relative paths
    if not pdf_path.is_absolute():
        pdf_path = project_root / pdf_path

    if not pdf_path.exists():
        return {"error": f"PDF not found: {pdf_path}"}

    # Read the PDF
    try:
        reader = PdfReader(str(pdf_path))
    except Exception as e:
        return {"error": f"Failed to open PDF: {e}"}

    text = ""
    for page in reader.pages:
        page_text = page.extract_text() or ""
        text += page_text
        if len(text) >= max_chars:
            break

    if not text.strip():
        return {"error": "No extractable text found (may be a scanned image PDF)."}

    return {
        "path": str(pdf_path),
        "length": len(text),
        "preview": text[:max_chars],
    }


# ------------------------------------------------------------
# 5) Run MCP Server
# ------------------------------------------------------------
if __name__ == "__main__":
    mcp.run()  # STDIO mode