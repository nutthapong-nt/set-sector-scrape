import requests


def get_page(stock_symbol: str, timeout: int = 10) -> str:
    url = f"https://www.set.or.th/en/market/product/stock/quote/{stock_symbol}/company-profile/information"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/115.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Failed to fetch page for '{stock_symbol}': {e}")
