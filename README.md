# Binance Futures Trading Bot (Simulated)

## Overview
This project demonstrates a structured CLI-based trading bot architecture designed for Binance Futures (USDT-M).

Due to regional restrictions accessing Binance Futures Testnet from India, order execution is simulated while preserving full API structure, validation logic, and logging behavior.

## Features
- Supports MARKET and LIMIT orders
- BUY and SELL side support
- CLI-based interface using argparse
- Structured modular architecture
- Input validation
- Logging to file (trading_bot.log)
- Exception handling

## Project Structure
## How to Run

### Market Order Example
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order Example
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

## Future Improvements
- Real Testnet API integration
- Stop-Loss / Take-Profit support
- Leverage parameter support
- Enhanced CLI prompts
