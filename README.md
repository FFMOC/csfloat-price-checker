# CSFloat Price Checker

This project is a simple Python script for monitoring skin prices on [csfloat.com](https://csfloat.com/).  
The script compares your custom price with the current market price and highlights results directly in an Excel file.

## 🚀 Features
- Reads item URLs from Excel (`text.xlsx`)
- Scrapes the market price from csfloat.com (via Playwright)
- Compares your price with the scraped price
- Writes results into Excel with highlights:
  - 🟩 Green — your price is the best (`Best`)
  - 🟥 Red — there is a cheaper offer (`Not best`)
  - 🟦 Blue — site price is lower than yours (`Check`)

## 📂 Project Structure
```
market_parser/
├── getPrice.py      # module for scraping price
├── main.py          # main script
├── text.xlsx        # sample Excel with items
├── requirements.txt # dependencies
└── README.md        # documentation
```

## ⚙️ Installation & Run

1. Clone the repository:
   ```bash
   https://github.com/FFMOC/csfloat-price-checker.git
   cd csfloat-price-checker
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / Mac
   venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the script:
   ```bash
   python main.py
   ```

## 📝 Excel Example
The file `text.xlsx` should have the following structure:

| Item URL | My Price | Site Price | ... | Result   |
|----------|----------|------------|-----|----------|
| link1    | 5.00     | 5.00       | ... | Best     |
| link2    | 4.80     | 5.00       | ... | Not best |
| link3    | 6.00     | 5.00       | ... | Check    |

## 🔧 Requirements
- Python 3.10+
- `playwright`
- `openpyxl`

Before the first run, install Playwright browsers:
```bash
playwright install
```

---

👨‍💻 Built as a **pet project** for portfolio.
