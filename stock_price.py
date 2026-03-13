import yfinance as yf

# Prompt User for input
query = input("Enter company name or ticker: ")

# Search for matching tickers
print(f"\nsearching for '{query}'...")
search = yf.Search(query, max_results=5)
results = search.quotes

if not results:
    print("No results found.")
    exit()

# Show options to user
print(f"\nfound the following matches")
for i, r in enumerate(results):
    name = r.get("longname") or r.get("shortname", "unknown")
    symbol = r.get("symbol", "?")
    exchange = r.get("exchange", "?")
    print(f"    [{i+1}] {name} ({symbol}) - {exchange}")

# Let user pick
choice = int(input("\nSelect a number: ")) - 1
selected = results[choice]
ticker_symbol = selected["symbol"]

# Fetch full data
print(f"\nFetching data for {ticker_symbol}...\n")
stock = yf.Ticker(ticker_symbol)
info = stock.info

def fmt(val, prefix="", suffix="", billions=False):
    """Format numbers cleanly, handle missing data"""
    if val is None:
        return "N/A"
    if billions:
        return f"{prefix}{val/1_000_000_000:.2f}B{suffix}"
    return f"{prefix}{val}{suffix}"

def fmt_pct(val):
    if val is None:
        return "N/A"
    return f"{val*100:.1f}%"

def fmt_pct_raw(val):
    if val is None:
        return "N/A"
    return f"{val:.2f}%"

print(f"=========== {info.get('longname', ticker_symbol)} ===========")
print(f"Sector:     {info.get('sector', 'N/A')}")
print(f"industry:   {info.get('industry', 'N/A')}")

print("\n--- Price ---")
print(f"Current price:  {fmt(info.get('currentprice'), prefix='$')}")
print(f"52w High:       {fmt(info.get('fiftyTwoWeekHigh'), prefix='$')}")
print(f"52w Low:        {fmt(info.get('fiftyTwoWeekLow'), prefix='$')}")
print(f"Market Cap:     {fmt(info.get('marketCap'), billions=True, prefix='$')}")

print("\n--- Valuation ---")
print(f"P/E Ratio:      {fmt(info.get('trailingPE'))}")
print(f"Forward P/E:    {fmt(info.get('forwardPE'))}")
print(f"P/B Ratio       {fmt(info.get('priceToBook'))}")

print("\n--- Balance Sheet ---")
print(f"Total Assets:   {fmt(info.get('totalAssets'), billions=True, prefix='$')}")
print(f"Total Debt:     {fmt(info.get('totalDebt'), billions=True, prefix='$')}")
print(f"Cash:           {fmt(info.get('totalCash'), billions=True, prefix='$')}")
print(f"Current Ratio:  {fmt(info.get('currentRatio'))}")
print(f"Debt/Equity:    {fmt(info.get('debtToEquity'))}")

print("\n--- Profitability ---")
print(f"Revenue:        {fmt(info.get('totalRevenue'), billions=True, prefix='$')}")
print(f"Gross Margins:  {fmt_pct(info.get('grossMargins'))}")
print(f"Profit Margins: {fmt_pct(info.get('profitMargins'))}")
print(f"ROE:            {fmt_pct(info.get('returnOnEquity'))}")
print(f"Revenue Growth: {fmt_pct(info.get('revenueGrowth'))}")

print("\n--- Dividends ---")
print(f"Dividend Yield: {fmt_pct_raw(info.get('dividendYield'))}")
print(f"Payout Ratio:   {fmt_pct(info.get('payoutRatio'))}")
