import requests
import xml.etree.ElementTree as ET


ARXIV_API = "http://export.arxiv.org/api/query"


def search_arxiv_papers(query: str, max_results: int = 3):
    """
    Search arXiv for research papers related to the query.
    """

    params = {
        "search_query": f"ti:{query} OR abs:{query}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
    }

    response = requests.get(ARXIV_API, params=params, timeout=20)

    papers = []

    if response.status_code != 200:
        return papers

    root = ET.fromstring(response.text)

    for entry in root.findall("{http://www.w3.org/2005/Atom}entry"):
        title = entry.find("{http://www.w3.org/2005/Atom}title").text.strip()
        link = entry.find("{http://www.w3.org/2005/Atom}id").text.strip()
        published = entry.find("{http://www.w3.org/2005/Atom}published").text[:4]

        papers.append({
            "title": title,
            "url": link,
            "year": published
        })

    return papers