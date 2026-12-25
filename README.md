```markdown
# 🔬 ResearchMind — Multi-Agent AI Research Assistant

ResearchMind is a multi-agent AI application built with **LangChain**, **Google Gemini**, **Tavily**, and **Streamlit**. Four specialized agents collaborate sequentially to search the web, scrape deep content from top sources, draft a structured research report, and critically evaluate the final output.

---

## ✨ Features

- **4-Stage Multi-Agent Pipeline:**
  1. **Search Agent** — Queries Tavily to gather recent, reliable web results (titles, URLs, and snippets).
  2. **Reader Agent** — Picks the most relevant URL and scrapes clean text content using `BeautifulSoup`.
  3. **Writer Chain** — Synthesizes the search results and scraped content into a structured Markdown report (Introduction, Key Findings, Conclusion, Sources).
  4. **Critic Chain** — Audits the report, assigns a quality score (`X/10`), and lists strengths, areas to improve, and a one-line verdict.
- **Interactive Streamlit UI:** Glassmorphic dark theme with live pipeline step tracking, progress bar, clickable quick-launch topics, tabbed outputs, and one-click Markdown report download.
- **CLI Support:** Run the entire pipeline directly from the terminal via `pipeline.py`.

---

## 📁 Project Structure

```text
multi-Agent/
├── app.py              # Streamlit web application UI
├── pipeline.py         # CLI runner for the 4-step research pipeline
├── agents.py           # LangChain agents (search, reader) & LCEL chains (writer, critic)
├── tools.py            # Custom @tool functions (web_search via Tavily, scrape_url via BeautifulSoup)
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes .env, .venv/, and cache files
└── .env                # API keys (not committed to GitHub)

```

---

## 🚀 Setup & Installation

### 1. Clone the repository

```bash
git clone [https://github.com/vikashg450/multi-Agent.git](https://github.com/vikashg450/multi-Agent.git)
cd multi-Agent

```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\activate

```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate

```

### 3. Install dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure environment variables

Create a `.env` file in the root directory and add your API keys:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key

```

---

## 💻 Usage

### Option 1: Run the Streamlit Web App

```bash
streamlit run app.py

```

### Option 2: Run via Command Line

```bash
python pipeline.py

```

### Test individual components

```bash
python tools.py    # Tests Tavily search & URL scraping
python agents.py   # Tests the search agent

```

---

## 🛠️ Tech Stack

* **LLM:** Google Gemini (`gemini-3.5-flash-lite`) via `langchain-google-genai`
* **Orchestration:** LangChain (`create_agent`, LCEL prompt chains)
* **Web Search & Scraping:** Tavily API, `requests`, `beautifulsoup4`
* **Frontend:** Streamlit
* **Utilities:** `python-dotenv`, `rich`

---

## 👤 Author

**Vikash Kumar**

GitHub: [@vikashg450](https://github.com/vikashg450)

