import os
from module.extraction import extract_industry_and_sector
from module.page import get_page

TOP_ESG_2024 = ["ACE","AJ","AMATA","BANPU","BAY","BBL","BCPG","BEM","BGC","BGRIM","BKIH","BPP","BTG","CENTEL","CKP","CPALL","CPF","CPN","DITTO","GPSC","GULF","IVL","KBANK","KTB","KTC","M-CHAI","MC","MFEC","MTC","NOBLE","OR","ORI","PB","PR9","PTT","PTTGC","RATCH","SABINA","SCC","SCGP","SIRI","SJWD","STA","STGT","TEGH","TFMAMA","TOP","THCOM","TISCO","TMT","TPBI","TPIPP","TTB","TVO","WHA","WHAUP"]

def get_sector(symbol: str):
    page = get_page(symbol)
    return extract_industry_and_sector(page)


def main():
    result = ["stock,industry,sector"]

    for idx, stock in enumerate(TOP_ESG_2024, start=1):
        try:
            print(f"[{idx}/{len(TOP_ESG_2024)}] Fetching: {stock}")
            industry, sector = get_sector(stock)
            result.append(f"{stock},{industry},{sector}")
        except Exception as e:
            print(f"❌ Error fetching {stock}: {e}")
            result.append(f"{stock},,")  # a default in error

    result_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "result.csv")
    with open(result_path, "w", encoding="utf-8") as f:
        f.write("\n".join(result))

    print("✅ Finished writing result.csv")


if __name__ == "__main__":
    main()
