import re
from typing import Tuple

def extract_industry_and_sector(page: str) -> Tuple[str, str]:
    industry_match = re.search(r'industryName\s*:\s*"([^"]+)"', page)
    sector_match = re.search(r'sectorName\s*:\s*"([^"]+)"', page)

    industry = industry_match.group(1) if industry_match else ""
    sector = sector_match.group(1) if sector_match else ""

    return industry, sector
