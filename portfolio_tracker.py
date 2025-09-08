import json
import time
from datetime import datetime
# Import will be handled by the calling module

class PortfolioTracker:
    def __init__(self, bot):
        self.bot = bot
        self.trades_file = 'trade_history.json'
        
    def save_trade(self, trade_data):
        """Save trade to history file"""
        try:
            with open(self.trades_file, 'r') as f:
                trades = json.load(f)
        except FileNotFoundError:
            trades = []
        
        trade_data['timestamp'] = datetime.now().isoformat()
        trades.append(trade_data)
        
        with open(self.trades_file, 'w') as f:
            json.dump(trades, f, indent=2)
    
    def get_portfolio_summary(self):
        """Get comprehensive portfolio summary"""
        account = self.bot.get_account_info()
        positions = self.bot.get_position_info()
        
        if not account or not positions:
            return {
                'timestamp': datetime.now().isoformat(),
                'total_balance': 0,
                'available_balance': 0,
                'unrealized_pnl': 0,
                'active_positions': []
            }
        
        summary = {
            'timestamp': datetime.now().isoformat(),
            'total_balance': float(account.get('totalWalletBalance', 0)),
            'available_balance': float(account.get('availableBalance', 0)),
            'unrealized_pnl': float(account.get('totalUnrealizedProfit', 0)),
            'active_positions': []
        }
        
        for pos in positions:
            if float(pos['positionAmt']) != 0:
                summary['active_positions'].append({
                    'symbol': pos['symbol'],
                    'size': float(pos['positionAmt']),
                    'entry_price': float(pos['entryPrice']),
                    'mark_price': float(pos['markPrice']),
                    'pnl': float(pos['unRealizedProfit']),
                    'percentage': float(pos.get('percentage', 0))
                })
        
        return summary
    
    def calculate_win_rate(self):
        """Calculate win rate from trade history"""
        try:
            with open(self.trades_file, 'r') as f:
                trades = json.load(f)
            
            if not trades:
                return 0, 0, 0
            
            wins = sum(1 for trade in trades if trade.get('pnl', 0) > 0)
            total = len(trades)
            win_rate = (wins / total) * 100 if total > 0 else 0
            
            return wins, total, win_rate
        except FileNotFoundError:
            return 0, 0, 0

def risk_management_check(bot, symbol, quantity, side):
    """Basic risk management checks"""
    try:
        account = bot.get_account_info()
        if not account:
            return False, "Cannot get account info"
            
        balance = float(account.get('availableBalance', 0))
        
        # Get current price
        price = bot.get_symbol_price(symbol)
        if not price:
            return False, "Cannot get current price"
        
        # Calculate position value
        position_value = quantity * price
        
        # Risk check: Don't risk more than 10% of balance
        if position_value > balance * 0.1:
            return False, f"Position too large. Max recommended: {balance * 0.1 / price:.4f}"
        
        return True, "Risk check passed"
    except Exception as e:
        return False, f"Risk check failed: {e}"