import requests
from bs4 import BeautifulSoup


SEBI_BASE_URL = "https://www.sebi.gov.in/sebiweb/home/HomeAction.do"
SEBI_DOMAIN = "https://www.sebi.gov.in"


def fetch_sebi_page_number(page_number):
    """
    Fetch a specific page from SEBI Public Issues.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/139.0.0.0 Safari/537.36"
        )
    }

    params = {
        "doListing": "yes",
        "sid": "3",
        "ssid": "15",
        "page": page_number
    }

    print(f"Requesting SEBI page {page_number}...")

    response = requests.get(
        SEBI_BASE_URL,
        params=params,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    print(f"HTTP Status: {response.status_code}")
    print(f"Final URL: {response.url}")

    return response.text


def extract_links(html, page_number):
    """
    Extract relevant SEBI filing and document links.
    """

    soup = BeautifulSoup(html, "html.parser")

    records = []

    for link in soup.find_all("a"):

        text = link.get_text(" ", strip=True)
        href = link.get("href")

        if not text or not href:
            continue

        # Convert relative URLs to absolute URLs
        if href.startswith("/"):
            href = SEBI_DOMAIN + href

        # SEBI filing page
        if "sebi.gov.in/filings/public-issues/" in href:

            records.append({
            "title": text,
            "url": href,
            "type": "filing_page",
            "source": "SEBI",
            "page_number": page_number
        })

        # Direct SEBI document/PDF
        elif "sebi.gov.in/sebi_data/commondocs/" in href:

            records.append({
                "title": text,
                "url": href,
                "type": "document",
                "source": "SEBI",
                "page_number": page_number
            })

    return records

def inspect_filing_page(url):
    """
    Inspect one SEBI filing page to understand
    its structure and available document links.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/139.0.0.0 Safari/537.36"
        )
    }

    print()
    print("=" * 80)
    print("INSPECTING FILING PAGE")
    print("=" * 80)

    print(f"URL: {url}")

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    print(f"HTTP Status: {response.status_code}")

    soup = BeautifulSoup(response.text, "html.parser")

    print()
    print("PAGE TITLE:")
    print(soup.title.get_text(" ", strip=True) if soup.title else "Not found")

    print()
    print("HEADINGS:")
    for heading in soup.find_all(["h1", "h2", "h3", "h4"]):
        text = heading.get_text(" ", strip=True)

        if text:
            print(f"- {text}")

    print()
    print("DOCUMENT LINKS:")
    print("-" * 80)

    for link in soup.find_all("a"):

        text = link.get_text(" ", strip=True)
        href = link.get("href")

        if not text or not href:
            continue

        if href.startswith("/"):
            href = SEBI_DOMAIN + href

        if (
            "sebi_data/commondocs/" in href
            or
            href.lower().endswith(".pdf")
        ):
            print(f"TEXT : {text}")
            print(f"URL  : {href}")
            print("-" * 80)

def inspect_pagination(html):

    """
    Inspect SEBI pagination links.
    """

    soup = BeautifulSoup(html, "html.parser")

    print()
    print("=" * 80)
    print("PAGINATION LINKS")
    print("=" * 80)

    for link in soup.find_all("a"):

        text = link.get_text(" ", strip=True)
        href = link.get("href")
        onclick = link.get("onclick")

        if (
            (href and "searchFormNewsList" in href)
            or
            (onclick and "searchFormNewsList" in onclick)
        ):

            print(f"TEXT    : {text}")
            print(f"HREF    : {href}")
            print(f"ONCLICK : {onclick}")
            print("-" * 80)


def crawl_sebi_pages(start_page=1, end_page=3):
    """
    Crawl multiple SEBI Public Issues pages.
    """

    all_records = []

    for page_number in range(start_page, end_page + 1):

        print()
        print("=" * 80)
        print(f"PROCESSING PAGE {page_number}")
        print("=" * 80)

        try:
            html = fetch_sebi_page_number(page_number)

            records = extract_links(html, page_number)

            print(f"Records found on page {page_number}: {len(records)}")

            all_records.extend(records)

        except requests.RequestException as error:

            print(f"Error fetching page {page_number}: {error}")

    return all_records


def main():

    url = (
        "https://www.sebi.gov.in/filings/public-issues/"
        "sep-2026/madhur-iron-and-steel-india-limited-drhp_104575.html"
    )

    inspect_filing_page(url)



if __name__ == "__main__":
    main() 