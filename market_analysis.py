try:
    import numpy as np
except ImportError:
    # Fallback if numpy not available
    pass

class MarketAnalyzer:
    def __init__(self, bot):
        self.bot = bot
    
    def calculate_sma(self, prices, period):
        """Calculate Simple Moving Average"""
        if len(prices) < period:
            return None
        return sum(prices[-period:]) / period
    
    def calculate_rsi(self, prices, period=14):
        """Calculate RSI indicator"""
        if len(prices) < period + 1:
            return None
        
        deltas = [prices[i] - prices[i-1] for i in range(1, len(prices))]
        gains = [d if d > 0 else 0 for d in deltas]
        losses = [-d if d < 0 else 0 for d in deltas]
        
        avg_gain = sum(gains[-period:]) / period
        avg_loss = sum(losses[-period:]) / period
        
        if avg_loss == 0:
            return 100
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def get_market_analysis(self, symbol, interval='1h', limit=100):
        """Get comprehensive market analysis"""
        try:
            klines = self.bot.get_klines(symbol, interval, limit)
            if not klines:
                return None
            
            # Extract closing prices
            closes = [float(kline[4]) for kline in klines]
            current_price = closes[-1]
            
            # Calculate indicators
            sma_20 = self.calculate_sma(closes, 20)
            sma_50 = self.calculate_sma(closes, 50)
            rsi = self.calculate_rsi(closes)
            
            # Price change
            price_change = ((current_price - closes[-2]) / closes[-2]) * 100 if len(closes) > 1 else 0
            
            # Trend analysis
            trend = "NEUTRAL"
            if sma_20 and sma_50:
                if sma_20 > sma_50 and current_price > sma_20:
                    trend = "BULLISH"
                elif sma_20 < sma_50 and current_price < sma_20:
                    trend = "BEARISH"
            
            # RSI signals
            rsi_signal = "NEUTRAL"
            if rsi:
                if rsi > 70:
                    rsi_signal = "OVERBOUGHT"
                elif rsi < 30:
                    rsi_signal = "OVERSOLD"
            
            return {
                'symbol': symbol,
                'current_price': current_price,
                'price_change_24h': price_change,
                'sma_20': sma_20 or 0,
                'sma_50': sma_50 or 0,
                'rsi': rsi or 50,
                'trend': trend,
                'rsi_signal': rsi_signal,
                'recommendation': self._get_recommendation(trend, rsi_signal, rsi)
            }
        except Exception as e:
            print(f"Error in market analysis: {e}")
            return None
    
    def _get_recommendation(self, trend, rsi_signal, rsi):
        """Generate trading recommendation"""
        if trend == "BULLISH" and rsi_signal != "OVERBOUGHT":
            return "BUY"
        elif trend == "BEARISH" and rsi_signal != "OVERSOLD":
            return "SELL"
        elif rsi_signal == "OVERSOLD":
            return "POTENTIAL_BUY"
        elif rsi_signal == "OVERBOUGHT":
            return "POTENTIAL_SELL"
        else:
            return "HOLD"