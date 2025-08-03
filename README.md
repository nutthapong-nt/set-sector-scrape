# SET-SECTOR SCAPE 🏦🇹🇭

**SET-SECTOR SCAPE** is a Python-based web scraping project that collects and categorizes data from the Stock Exchange of Thailand (SET), focusing on sectors and industries

---

## 🔍 Features

- Scrapes **sector** and **industry** information for SET-listed stocks.
- Outputs clean, structured CSV data.
- Lightweight and easy to extend for more stock data.
- Handles common formatting and response issues gracefully.

---

## 📁 Output

- `result.csv` with the format:

  ```csv
  stock,industry,sector
  ACE,RESOURC,ENERG
  AJ,INDUS,PKG
  AMATA,PROPCON,PROP
  BANPU,RESOURC,ENERG
  BAY,FINCIAL,BANK
  BBL,FINCIAL,BANK
  ```

## ⚠️ Known Issues

- Some stocks return JavaScript-based variables instead of direct string values for sector and industry.
- For example:

  ```js
  industryName: gQ,
  sectorName: gR
  ```

- In these cases, the actual values are dynamically loaded through JavaScript after the page is rendered. Since this scraper uses static HTML from requests, such values cannot be extracted and will appear blank in the output.

- Affected stocks (e.g. MTC) may require JavaScript rendering tools like Selenium, Playwright, or requests-html to fully extract this information.
