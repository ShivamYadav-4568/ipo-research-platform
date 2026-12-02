import requests
import json
from pathlib import Path


NSE_BASE_URL = "https://www.nseindia.com"


def create_session():

    session = requests.Session()

    session.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/139.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json,text/plain,*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.nseindia.com/market-data/all-upcoming-issues-ipo",
        "Connection": "keep-alive"
    })

    return session


def get_past_issues(session):

    url = f"{NSE_BASE_URL}/api/public-past-issues"

    print("=" * 80)
    print("FETCHING NSE PAST IPO DATA")
    print("=" * 80)

    response = session.get(
        url,
        timeout=30
    )

    print(f"Response status code: {response.status_code}")
    print(f"Content-type         : {response.headers.get('Content-Type')}")
    print(f"Response size        : {len(response.content)} bytes")

    response.raise_for_status()

    return response.json()


def save_raw_data(data):

    output_path = Path("../data/raw/nse_past_issues.json")

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=2,
            ensure_ascii=False
        )

    print()
    print(f"Raw data saved to:")
    print(output_path)

def get_ipo_detail(session, symbol, series):

    url = f"{NSE_BASE_URL}/api/ipo-detail"

    params = {
        "symbol": symbol,
        "series": series
    }

    response = session.get(
        url,
        params=params,
        timeout=30
    )

    print()
    print("=" * 80)
    print(f"FETCHING IPO DETAIL: {symbol}")
    print("=" * 80)

    print(f"URL           : {response.url}")
    print(f"HTTP Status   : {response.status_code}")
    print(f"Content-Type  : {response.headers.get('Content-Type')}")
    print(f"Response Size : {len(response.content)} bytes")

    response.raise_for_status()

    return response.json()

def main():

    session = create_session()

    data = get_ipo_detail(
        session,
        symbol="VEEGALAND",
        series="BE"
    )

    print()
    print("DATA TYPE:")
    print(type(data))

    print()
    print("IPO DETAIL:")
    print("-" * 80)

    print(json.dumps(data, indent=2)[:10000])


if __name__ == "__main__":
    main()