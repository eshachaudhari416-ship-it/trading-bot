# Binance Futures Testnet Trading Bot

## Overview

This project is a command-line trading bot built in Python that supports placing MARKET and LIMIT orders on the Binance Futures Testnet.

The bot includes:

* Command-line interface (CLI)
* Order validation
* Logging of order activity
* Support for MARKET and LIMIT orders
* Environment variable configuration using `.env`

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository_url>
cd trading_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
API_KEY=YOUR_BINANCE_TESTNET_API_KEY
API_SECRET=YOUR_BINANCE_TESTNET_API_SECRET
```

---

## Running the Bot

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

---

## Logging

Order activity is recorded in:

```text
bot.log
```

The log file contains order responses and error information.

---

## Assumptions

* Binance Futures Testnet API credentials are available.
* API keys are stored securely in the `.env` file.
* Users provide valid trading symbols supported by Binance Futures Testnet.
* LIMIT orders require a price parameter.
* MARKET orders execute immediately at the current market price.

---

## Dependencies

* python-binance
* python-dotenv

Install using:

```bash
pip install -r requirements.txt
```
