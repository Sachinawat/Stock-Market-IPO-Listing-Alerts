# mcp_tools.py

import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta

def get_new_nse_listings():
    """
    Scrape NSE India new listings page for IPOs listed within the last month.
    """
    url = "https://www.nseindia.com/market-data/new-listings-equities"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    }
    try:
        session = requests.Session()
        resp = session.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        table = soup.find("table")
        if not table:
            return []
        rows = table.find_all("tr")[1:]  # skip header
        listings = []
        one_month_ago = datetime.now() - timedelta(days=30)
        for row in rows:
            cols = [td.get_text(strip=True) for td in row.find_all("td")]
            if len(cols) < 5:
                continue
            # Example columns: [Company, Industry, Listing Date, Price, ...]
            company = cols[0]
            industry = cols[1]
            date_str = cols[2]
            price = cols[3]
            try:
                list_date = datetime.strptime(date_str, "%d-%b-%Y")
            except Exception:
                continue
            if list_date >= one_month_ago:
                listings.append({
                    "company": company,
                    "industry": industry,
                    "time": list_date.strftime("%Y-%m-%d"),
                    "price": price
                })
        return listings
    except Exception as e:
        print(f"Error scraping NSE: {e}")
        return []