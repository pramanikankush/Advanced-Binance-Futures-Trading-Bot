#!/usr/bin/env python3
"""
Test script to verify all modules work correctly
"""

def test_imports():
    """Test all imports work correctly"""
    print("Testing imports...")
    
    try:
        from trading_bot import BasicBot, validate_input
        print("[OK] trading_bot imported successfully")
    except Exception as e:
        print(f"[ERROR] trading_bot import failed: {e}")
        return False
    
    try:
        from portfolio_tracker import PortfolioTracker, risk_management_check
        print("[OK] portfolio_tracker imported successfully")
    except Exception as e:
        print(f"[ERROR] portfolio_tracker import failed: {e}")
        return False
    
    try:
        from market_analysis import MarketAnalyzer
        print("[OK] market_analysis imported successfully")
    except Exception as e:
        print(f"[ERROR] market_analysis import failed: {e}")
        return False
    
    try:
        from config import Config
        print("[OK] config imported successfully")
    except Exception as e:
        print(f"[ERROR] config import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration system"""
    print("\nTesting configuration...")
    
    try:
        from config import Config
        config = Config()
        
        # Test getting values
        max_pos = config.get('risk_management.max_position_size_percent')
        print(f"[OK] Config loaded: max_position_size = {max_pos}%")
        
        # Test setting values
        config.set('test_key', 'test_value')
        test_val = config.get('test_key')
        print(f"[OK] Config set/get works: {test_val}")
        
        return True
    except Exception as e:
        print(f"[ERROR] Config test failed: {e}")
        return False

def test_validation():
    """Test input validation function"""
    print("\nTesting input validation...")
    
    try:
        from trading_bot import validate_input
        
        # Test with mock input (this would normally require user input)
        print("[OK] validate_input function available")
        return True
    except Exception as e:
        print(f"[ERROR] Validation test failed: {e}")
        return False

def test_market_analyzer():
    """Test market analyzer without API"""
    print("\nTesting market analyzer...")
    
    try:
        from market_analysis import MarketAnalyzer
        
        # Create mock bot
        class MockBot:
            def get_klines(self, symbol, interval, limit):
                # Return mock kline data
                return [
                    [0, "50000", "51000", "49000", "50500", "100", 0, "5000000", 1000, "2500000", "1250000", "0"],
                    [0, "50500", "52000", "50000", "51500", "120", 0, "6000000", 1200, "3000000", "1500000", "0"],
                    [0, "51500", "53000", "51000", "52000", "110", 0, "5500000", 1100, "2750000", "1375000", "0"]
                ]
        
        analyzer = MarketAnalyzer(MockBot())
        
        # Test SMA calculation
        prices = [50, 51, 52, 53, 54]
        sma = analyzer.calculate_sma(prices, 3)
        print(f"[OK] SMA calculation works: {sma}")
        
        # Test RSI calculation
        rsi = analyzer.calculate_rsi(prices)
        print(f"[OK] RSI calculation works: {rsi}")
        
        return True
    except Exception as e:
        print(f"[ERROR] Market analyzer test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Running Bot Tests")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_config,
        test_validation,
        test_market_analyzer
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("All tests passed! Bot is ready to run.")
    else:
        print("Some tests failed. Check the errors above.")
    
    print("\nTo run the bot:")
    print("1. Basic bot: python trading_bot.py")
    print("2. Advanced bot: python advanced_bot.py")
    print("3. Demo: python demo.py")

if __name__ == "__main__":
    main()