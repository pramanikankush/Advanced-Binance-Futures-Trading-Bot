# 🚀 Advanced Binance Futures Trading Bot

A comprehensive trading bot for Binance Futures Testnet with advanced features including market analysis, portfolio tracking, risk management, and multiple order types.

## 🌟 Key Features

### Core Trading
- ✅ Market, Limit, and Stop-Limit orders
- ✅ OCO (One-Cancels-Other) orders
- ✅ Bulk order placement
- ✅ Smart orders with market analysis
- ✅ Position and leverage management

### Advanced Analytics
- 📊 Technical analysis (SMA, RSI indicators)
- 📈 Real-time market analysis
- 💼 Portfolio tracking and PnL calculation
- 📋 Trade history and win rate statistics
- ⚠️ Risk assessment and management

### Professional Features
- 🔧 Configurable bot settings
- 📝 Comprehensive logging system
- 🛡️ Built-in risk management
- 🎯 Trading recommendations
- 📊 Account summary and monitoring

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get Binance Testnet API credentials:**
   - Register at https://testnet.binancefuture.com
   - Generate API Key and Secret
   - Enable Futures trading permissions

3. **Run the basic bot:**
   ```bash
   python trading_bot.py
   ```

4. **Run the advanced bot:**
   ```bash
   python advanced_bot.py
   ```

## 📁 Project Structure

```
├── trading_bot.py          # Core trading functionality
├── advanced_bot.py         # Enhanced UI with all features
├── portfolio_tracker.py    # Portfolio and trade tracking
├── market_analysis.py      # Technical analysis tools
├── config.py              # Configuration management
├── requirements.txt       # Dependencies
└── README.md             # Documentation
```

## 🎮 Usage Options

### Basic Bot (trading_bot.py)
- Market Orders
- Limit Orders
- Stop-Limit Orders
- OCO Orders
- Order Management
- Position Tracking

### Advanced Bot (advanced_bot.py)
- All basic features +
- Market Analysis with RSI/SMA
- Smart order placement
- Bulk operations
- Risk assessment
- Portfolio analytics
- Configuration management

## 📊 Technical Indicators

- **SMA (Simple Moving Average)**: 20 and 50 period
- **RSI (Relative Strength Index)**: 14 period
- **Trend Analysis**: Bullish/Bearish/Neutral
- **Trading Signals**: Buy/Sell/Hold recommendations

## 🛡️ Risk Management

- Position size validation (max 10% of balance)
- Real-time risk ratio monitoring
- Leverage management
- Stop-loss recommendations
- Portfolio exposure tracking

## 📝 Logging & Tracking

- All API calls logged to `trading_bot.log`
- Trade history saved to `trade_history.json`
- Configuration stored in `bot_config.json`
- Win rate and performance statistics

## 🔧 Configuration

Customizable settings include:
- Risk management parameters
- Default trading pairs
- Position size limits
- Alert thresholds
- Leverage settings

## 🎯 Bonus Features Implemented

1. **OCO Orders**: Advanced order type for risk management
2. **Market Analysis**: Technical indicators and trend analysis
3. **Portfolio Tracking**: Comprehensive P&L and performance metrics
4. **Risk Management**: Automated position sizing and risk assessment
5. **Bulk Operations**: Multiple order placement and management
6. **Smart Trading**: AI-assisted order placement with market analysis

## 🚨 Safety Features

- Testnet-only operations (no real money)
- Input validation and error handling
- Risk warnings and confirmations
- Position size limits
- Emergency stop functions

## 📈 Performance Tracking

- Real-time P&L calculation
- Win/loss ratio statistics
- Portfolio performance metrics
- Risk-adjusted returns
- Trade execution analytics

---

**Note**: This bot is designed for Binance Futures Testnet only. All trades are simulated with virtual funds.