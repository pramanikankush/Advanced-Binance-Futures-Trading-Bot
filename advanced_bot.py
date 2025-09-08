#!/usr/bin/env python3
"""
Advanced Binance Futures Trading Bot
Enhanced version with portfolio tracking, market analysis, and risk management
"""

from trading_bot import BasicBot, validate_input
from portfolio_tracker import PortfolioTracker, risk_management_check
from market_analysis import MarketAnalyzer
from config import Config
import logging

logger = logging.getLogger(__name__)

def display_advanced_menu():
    print("\n=== 🚀 ADVANCED TRADING BOT 🚀 ===")
    print("📊 TRADING:")
    print("1. Smart Market Order (with analysis)")
    print("2. Smart Limit Order (with analysis)")
    print("3. Place OCO Order")
    print("4. Bulk Orders")
    print("\n📈 ANALYSIS:")
    print("5. Market Analysis")
    print("6. Portfolio Summary")
    print("7. Risk Assessment")
    print("8. Trade History")
    print("\n⚙️  MANAGEMENT:")
    print("9. Set Leverage")
    print("10. Cancel All Orders")
    print("11. Close All Positions")
    print("12. Bot Configuration")
    print("\n❌ EXIT:")
    print("13. Exit")

def smart_order_with_analysis(bot, analyzer, tracker, order_type):
    """Place order with market analysis and risk management"""
    symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
    
    # Get market analysis
    analysis = analyzer.get_market_analysis(symbol)
    if analysis:
        print(f"\n📊 Market Analysis for {symbol}:")
        print(f"Current Price: ${analysis['current_price']:,.4f}")
        print(f"24h Change: {analysis['price_change_24h']:+.2f}%")
        print(f"Trend: {analysis['trend']}")
        print(f"RSI: {analysis['rsi']:.2f} ({analysis['rsi_signal']})")
        print(f"Recommendation: {analysis['recommendation']}")
    
    side = validate_input("Enter side (BUY/SELL): ", str, lambda x: x.upper() in ['BUY', 'SELL']).upper()
    quantity = validate_input("Enter quantity: ", float, lambda x: x > 0)
    
    # Risk management check
    risk_ok, risk_msg = risk_management_check(bot, symbol, quantity, side)
    print(f"Risk Check: {risk_msg}")
    
    if not risk_ok:
        proceed = input("Continue anyway? (y/N): ").lower() == 'y'
        if not proceed:
            return
    
    # Place order
    if order_type == 'market':
        order = bot.place_market_order(symbol, side, quantity)
    else:  # limit
        price = validate_input("Enter price: ", float, lambda x: x > 0)
        order = bot.place_limit_order(symbol, side, quantity, price)
    
    if order:
        print("✅ Order placed successfully!")
        # Save to trade history
        trade_data = {
            'symbol': symbol,
            'side': side,
            'quantity': quantity,
            'type': order_type,
            'order_id': order.get('orderId'),
            'status': order.get('status')
        }
        tracker.save_trade(trade_data)
    else:
        print("❌ Failed to place order")

def bulk_orders(bot):
    """Place multiple orders at once"""
    symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
    side = validate_input("Enter side (BUY/SELL): ", str, lambda x: x.upper() in ['BUY', 'SELL']).upper()
    
    num_orders = validate_input("Number of orders (1-10): ", int, lambda x: 1 <= x <= 10)
    base_quantity = validate_input("Base quantity per order: ", float, lambda x: x > 0)
    start_price = validate_input("Starting price: ", float, lambda x: x > 0)
    price_step = validate_input("Price step between orders: ", float, lambda x: x > 0)
    
    print(f"\nPlacing {num_orders} {side} orders for {symbol}...")
    
    for i in range(num_orders):
        price = start_price + (i * price_step)
        order = bot.place_limit_order(symbol, side, base_quantity, price)
        if order:
            print(f"✅ Order {i+1}: {order.get('orderId')} at ${price}")
        else:
            print(f"❌ Failed to place order {i+1}")

def main():
    print("🚀 Advanced Binance Futures Trading Bot")
    
    # Load configuration
    config = Config()
    
    # Get API credentials
    api_key = input("Enter your Binance API Key: ").strip()
    api_secret = input("Enter your Binance API Secret: ").strip()
    
    if not api_key or not api_secret:
        print("❌ API credentials are required!")
        return
    
    # Initialize components
    try:
        bot = BasicBot(api_key, api_secret, testnet=True)
        tracker = PortfolioTracker(bot)
        analyzer = MarketAnalyzer(bot)
        print("✅ Bot initialized successfully!")
    except Exception as e:
        print(f"❌ Failed to initialize bot: {e}")
        return
    
    while True:
        display_advanced_menu()
        choice = validate_input("Select option (1-13): ", int, lambda x: 1 <= x <= 13)
        
        if choice == 13:
            print("👋 Goodbye!")
            break
        elif choice == 1:
            smart_order_with_analysis(bot, analyzer, tracker, 'market')
        elif choice == 2:
            smart_order_with_analysis(bot, analyzer, tracker, 'limit')
        elif choice == 3:
            # OCO Order (existing implementation)
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            side = validate_input("Enter side (BUY/SELL): ", str, lambda x: x.upper() in ['BUY', 'SELL']).upper()
            quantity = validate_input("Enter quantity: ", float, lambda x: x > 0)
            price = validate_input("Enter limit price: ", float, lambda x: x > 0)
            stop_price = validate_input("Enter stop price: ", float, lambda x: x > 0)
            stop_limit_price = validate_input("Enter stop limit price: ", float, lambda x: x > 0)
            
            order = bot.place_oco_order(symbol, side, quantity, price, stop_price, stop_limit_price)
            if order:
                print("✅ OCO Order placed successfully!")
        elif choice == 4:
            bulk_orders(bot)
        elif choice == 5:
            # Market Analysis
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            analysis = analyzer.get_market_analysis(symbol)
            if analysis:
                print(f"\n📊 Detailed Analysis for {symbol}:")
                for key, value in analysis.items():
                    if isinstance(value, float):
                        print(f"{key}: {value:.4f}")
                    else:
                        print(f"{key}: {value}")
        elif choice == 6:
            # Portfolio Summary
            summary = tracker.get_portfolio_summary()
            wins, total, win_rate = tracker.calculate_win_rate()
            print(f"\n💼 Portfolio Summary:")
            print(f"Total Balance: ${summary['total_balance']:,.2f}")
            print(f"Unrealized PnL: ${summary['unrealized_pnl']:,.2f}")
            print(f"Active Positions: {len(summary['active_positions'])}")
            print(f"Win Rate: {win_rate:.1f}% ({wins}/{total})")
        elif choice == 7:
            # Risk Assessment
            account = bot.get_account_info()
            balance = float(account.get('totalWalletBalance', 0))
            positions = bot.get_position_info()
            
            total_exposure = sum(abs(float(pos['positionAmt']) * float(pos['markPrice'])) 
                               for pos in positions if float(pos['positionAmt']) != 0)
            
            risk_ratio = (total_exposure / balance * 100) if balance > 0 else 0
            
            print(f"\n⚠️  Risk Assessment:")
            print(f"Total Balance: ${balance:,.2f}")
            print(f"Total Exposure: ${total_exposure:,.2f}")
            print(f"Risk Ratio: {risk_ratio:.1f}%")
            
            if risk_ratio > 50:
                print("🔴 HIGH RISK - Consider reducing positions")
            elif risk_ratio > 25:
                print("🟡 MEDIUM RISK - Monitor closely")
            else:
                print("🟢 LOW RISK - Safe levels")
        elif choice == 8:
            # Trade History
            wins, total, win_rate = tracker.calculate_win_rate()
            print(f"\n📈 Trade Statistics:")
            print(f"Total Trades: {total}")
            print(f"Winning Trades: {wins}")
            print(f"Win Rate: {win_rate:.1f}%")
        elif choice == 9:
            # Set Leverage
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            leverage = validate_input("Enter leverage (1-125): ", int, lambda x: 1 <= x <= 125)
            result = bot.set_leverage(symbol, leverage)
            if result:
                print(f"✅ Leverage set to {leverage}x for {symbol}")
        elif choice == 10:
            # Cancel All Orders
            orders = bot.get_open_orders()
            if orders:
                for order in orders:
                    bot.cancel_order(order['symbol'], order['orderId'])
                print(f"✅ Cancelled {len(orders)} orders")
            else:
                print("No open orders to cancel")
        elif choice == 11:
            # Close All Positions
            positions = bot.get_position_info()
            closed = 0
            for pos in positions:
                if float(pos['positionAmt']) != 0:
                    side = 'SELL' if float(pos['positionAmt']) > 0 else 'BUY'
                    quantity = abs(float(pos['positionAmt']))
                    order = bot.place_market_order(pos['symbol'], side, quantity)
                    if order:
                        closed += 1
            print(f"✅ Closed {closed} positions")
        elif choice == 12:
            # Bot Configuration
            print("\n⚙️  Current Configuration:")
            print(f"Max Position Size: {config.get('risk_management.max_position_size_percent')}%")
            print(f"Max Daily Loss: {config.get('risk_management.max_daily_loss_percent')}%")
            print(f"Default Leverage: {config.get('risk_management.default_leverage')}x")

if __name__ == "__main__":
    main()