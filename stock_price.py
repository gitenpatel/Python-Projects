import yfinance as yf

# Define which ticker to look up
ticker = "NQ=F" # NQ Futures. Change to any symbol to get details e.g. "AAPL", "SPY"

# Fetch the data
stock = yf.Ticker(ticker)
info = stock.fast_info

# Print the results
print(f"--- {ticker} ---")
print(f"Current price:  {info.last_price:.2f}")
print(f"Previous close: {info.previous_close:.2f}")
print(f"Day high:   {info.day_high:.2f}")
print(f"Day low:    {info.day_low:.2f}")
