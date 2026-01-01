import requests
from bs4 import BeautifulSoup

def scrape_job_page(url, max_chars=3000):
    """
    Scrape a job page and return visible text
    """
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        page_text = soup.get_text(separator=" ", strip=True)

        # Limit text size for LLM
        return page_text[:max_chars]

    except Exception as e:
        return None
