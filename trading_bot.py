import logging
import sys
import json
import time
from datetime import datetime
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('trading_bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            self.client.API_URL = 'https://testnet.binancefuture.com'
            self.positions = {}
            logger.info("Bot initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize bot: {e}")
            raise

    def get_account_info(self):
        """Get account information"""
        try:
            info = self.client.futures_account()
            logger.info("Account info retrieved successfully")
            return info
        except BinanceAPIException as e:
            logger.error(f"API error getting account info: {e}")
            return None

    def place_market_order(self, symbol, side, quantity):
        """Place a market order"""
        try:
            logger.info(f"Placing market order: {side} {quantity} {symbol}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=Client.ORDER_TYPE_MARKET,
                quantity=quantity
            )
            logger.info(f"Market order placed successfully: {order}")
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Error placing market order: {e}")
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        """Place a limit order"""
        try:
            logger.info(f"Placing limit order: {side} {quantity} {symbol} at {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=Client.ORDER_TYPE_LIMIT,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            logger.info(f"Limit order placed successfully: {order}")
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Error placing limit order: {e}")
            return None

    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price):
        """Place a stop-limit order (bonus feature)"""
        try:
            logger.info(f"Placing stop-limit order: {side} {quantity} {symbol} at {price}, stop at {stop_price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=Client.ORDER_TYPE_STOP,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price,
                stopPrice=stop_price
            )
            logger.info(f"Stop-limit order placed successfully: {order}")
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Error placing stop-limit order: {e}")
            return None

    def get_order_status(self, symbol, order_id):
        """Get order status"""
        try:
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            logger.info(f"Order status retrieved: {order['status']}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Error getting order status: {e}")
            return None

    def get_symbol_price(self, symbol):
        """Get current symbol price"""
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            return float(ticker['price'])
        except BinanceAPIException as e:
            logger.error(f"Error getting price for {symbol}: {e}")
            return None

    def get_position_info(self, symbol=None):
        """Get position information"""
        try:
            positions = self.client.futures_position_information(symbol=symbol)
            return positions
        except BinanceAPIException as e:
            logger.error(f"Error getting position info: {e}")
            return None

    def place_oco_order(self, symbol, side, quantity, price, stop_price, stop_limit_price):
        """Place OCO (One-Cancels-Other) order"""
        try:
            logger.info(f"Placing OCO order: {side} {quantity} {symbol}")
            # Place limit order
            limit_order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=Client.ORDER_TYPE_LIMIT,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            # Place stop-loss order
            stop_side = Client.SIDE_SELL if side == Client.SIDE_BUY else Client.SIDE_BUY
            stop_order = self.client.futures_create_order(
                symbol=symbol,
                side=stop_side,
                type=Client.ORDER_TYPE_STOP_MARKET,
                quantity=quantity,
                stopPrice=stop_price
            )
            logger.info(f"OCO orders placed: Limit {limit_order['orderId']}, Stop {stop_order['orderId']}")
            return {'limit_order': limit_order, 'stop_order': stop_order}
        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Error placing OCO order: {e}")
            return None

    def cancel_order(self, symbol, order_id):
        """Cancel an order"""
        try:
            result = self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
            logger.info(f"Order {order_id} cancelled successfully")
            return result
        except BinanceAPIException as e:
            logger.error(f"Error cancelling order: {e}")
            return None

    def get_open_orders(self, symbol=None):
        """Get all open orders"""
        try:
            orders = self.client.futures_get_open_orders(symbol=symbol)
            return orders
        except BinanceAPIException as e:
            logger.error(f"Error getting open orders: {e}")
            return None

    def set_leverage(self, symbol, leverage):
        """Set leverage for a symbol"""
        try:
            result = self.client.futures_change_leverage(symbol=symbol, leverage=leverage)
            logger.info(f"Leverage set to {leverage}x for {symbol}")
            return result
        except BinanceAPIException as e:
            logger.error(f"Error setting leverage: {e}")
            return None

    def get_klines(self, symbol, interval='1m', limit=100):
        """Get candlestick data"""
        try:
            klines = self.client.futures_klines(symbol=symbol, interval=interval, limit=limit)
            return klines
        except BinanceAPIException as e:
            logger.error(f"Error getting klines: {e}")
            return None

    def calculate_pnl(self, symbol):
        """Calculate unrealized PnL for a position"""
        try:
            positions = self.get_position_info(symbol)
            if positions:
                for pos in positions:
                    if float(pos['positionAmt']) != 0:
                        return {
                            'symbol': pos['symbol'],
                            'size': pos['positionAmt'],
                            'entry_price': pos['entryPrice'],
                            'mark_price': pos['markPrice'],
                            'pnl': pos['unRealizedProfit'],
                            'percentage': pos['percentage']
                        }
            return None
        except Exception as e:
            logger.error(f"Error calculating PnL: {e}")
            return None

def validate_input(prompt, input_type=str, validator=None):
    """Validate user input"""
    while True:
        try:
            value = input_type(input(prompt))
            if validator and not validator(value):
                print("Invalid input. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input type. Please try again.")

def display_menu():
    print("\n=== Advanced Trading Bot ===")
    print("1. Place Market Order")
    print("2. Place Limit Order") 
    print("3. Place Stop-Limit Order")
    print("4. Place OCO Order")
    print("5. Check Order Status")
    print("6. View Open Orders")
    print("7. Cancel Order")
    print("8. View Positions & PnL")
    print("9. Set Leverage")
    print("10. Get Symbol Price")
    print("11. View Account Summary")
    print("12. Exit")

def main():
    print("=== Binance Futures Trading Bot ===")
    
    # Get API credentials
    api_key = input("Enter your Binance API Key: ").strip()
    api_secret = input("Enter your Binance API Secret: ").strip()
    
    if not api_key or not api_secret:
        print("API credentials are required!")
        return
    
    # Initialize bot
    try:
        bot = BasicBot(api_key, api_secret, testnet=True)
    except Exception as e:
        print(f"Failed to initialize bot: {e}")
        return
    
    # Get account info
    account = bot.get_account_info()
    if account:
        print(f"Account Balance: {account.get('totalWalletBalance', 'N/A')} USDT")
    
    while True:
        display_menu()
        choice = validate_input("Select option (1-12): ", int, lambda x: 1 <= x <= 12)
        
        if choice == 12:
            print("Exiting...")
            break
            
        if choice in [1, 2, 3, 4]:
            symbol = validate_input("Enter symbol (e.g., BTCUSDT): ", str, lambda x: len(x) > 0).upper()
            side = validate_input("Enter side (BUY/SELL): ", str, lambda x: x.upper() in ['BUY', 'SELL']).upper()
            quantity = validate_input("Enter quantity: ", float, lambda x: x > 0)
            
            if choice == 1:  # Market Order
                order = bot.place_market_order(symbol, side, quantity)
            elif choice == 2:  # Limit Order
                price = validate_input("Enter price: ", float, lambda x: x > 0)
                order = bot.place_limit_order(symbol, side, quantity, price)
            elif choice == 3:  # Stop-Limit Order
                price = validate_input("Enter limit price: ", float, lambda x: x > 0)
                stop_price = validate_input("Enter stop price: ", float, lambda x: x > 0)
                order = bot.place_stop_limit_order(symbol, side, quantity, price, stop_price)
            elif choice == 4:  # OCO Order
                price = validate_input("Enter limit price: ", float, lambda x: x > 0)
                stop_price = validate_input("Enter stop price: ", float, lambda x: x > 0)
                stop_limit_price = validate_input("Enter stop limit price: ", float, lambda x: x > 0)
                order = bot.place_oco_order(symbol, side, quantity, price, stop_price, stop_limit_price)
            
            if order:
                print(f"Order placed successfully!")
                if choice == 4:  # OCO order
                    print(f"Limit Order ID: {order['limit_order'].get('orderId')}")
                    print(f"Stop Order ID: {order['stop_order'].get('orderId')}")
                else:
                    print(f"Order ID: {order.get('orderId')}")
                    print(f"Status: {order.get('status')}")
                    print(f"Symbol: {order.get('symbol')}")
                    print(f"Side: {order.get('side')}")
                    print(f"Quantity: {order.get('origQty')}")
                    if 'price' in order:
                        print(f"Price: {order.get('price')}")
            else:
                print("Failed to place order. Check logs for details.")
                
        elif choice == 5:  # Check Order Status
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            order_id = validate_input("Enter order ID: ", int, lambda x: x > 0)
            
            order = bot.get_order_status(symbol, order_id)
            if order:
                print(f"Order Status: {order.get('status')}")
                print(f"Filled Quantity: {order.get('executedQty')}")
                print(f"Average Price: {order.get('avgPrice')}")
            else:
                print("Failed to get order status. Check logs for details.")
                
        elif choice == 6:  # View Open Orders
            symbol = input("Enter symbol (or press Enter for all): ").strip().upper() or None
            orders = bot.get_open_orders(symbol)
            if orders:
                print(f"\nOpen Orders ({len(orders)}):")
                for order in orders:
                    print(f"ID: {order['orderId']}, {order['symbol']}, {order['side']}, {order['origQty']}, {order['price']}")
            else:
                print("No open orders found.")
                
        elif choice == 7:  # Cancel Order
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            order_id = validate_input("Enter order ID: ", int, lambda x: x > 0)
            
            result = bot.cancel_order(symbol, order_id)
            if result:
                print(f"Order {order_id} cancelled successfully.")
            else:
                print("Failed to cancel order.")
                
        elif choice == 8:  # View Positions & PnL
            symbol = input("Enter symbol (or press Enter for all): ").strip().upper() or None
            positions = bot.get_position_info(symbol)
            if positions:
                print("\nActive Positions:")
                for pos in positions:
                    if float(pos['positionAmt']) != 0:
                        pnl_color = "📈" if float(pos['unRealizedProfit']) >= 0 else "📉"
                        print(f"{pnl_color} {pos['symbol']}: {pos['positionAmt']} @ {pos['entryPrice']} | PnL: {pos['unRealizedProfit']} USDT")
            else:
                print("No active positions.")
                
        elif choice == 9:  # Set Leverage
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            leverage = validate_input("Enter leverage (1-125): ", int, lambda x: 1 <= x <= 125)
            
            result = bot.set_leverage(symbol, leverage)
            if result:
                print(f"Leverage set to {leverage}x for {symbol}")
            else:
                print("Failed to set leverage.")
                
        elif choice == 10:  # Get Symbol Price
            symbol = validate_input("Enter symbol: ", str, lambda x: len(x) > 0).upper()
            price = bot.get_symbol_price(symbol)
            if price:
                print(f"{symbol} Current Price: ${price:,.4f}")
            else:
                print("Failed to get price.")
                
        elif choice == 11:  # Account Summary
            account = bot.get_account_info()
            if account:
                print("\n=== Account Summary ===")
                print(f"Total Balance: {account.get('totalWalletBalance', 'N/A')} USDT")
                print(f"Available Balance: {account.get('availableBalance', 'N/A')} USDT")
                print(f"Total Unrealized PnL: {account.get('totalUnrealizedProfit', 'N/A')} USDT")
                print(f"Total Margin Balance: {account.get('totalMarginBalance', 'N/A')} USDT")
            else:
                print("Failed to get account info.")

if __name__ == "__main__":
    main()