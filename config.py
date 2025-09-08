import json
import os

class Config:
    def __init__(self, config_file='bot_config.json'):
        self.config_file = config_file
        self.default_config = {
            'risk_management': {
                'max_position_size_percent': 10,
                'max_daily_loss_percent': 5,
                'default_leverage': 1
            },
            'trading_pairs': ['BTCUSDT', 'ETHUSDT', 'ADAUSDT', 'DOTUSDT'],
            'default_quantities': {
                'BTCUSDT': 0.001,
                'ETHUSDT': 0.01,
                'ADAUSDT': 10,
                'DOTUSDT': 1
            },
            'alerts': {
                'price_change_threshold': 5.0,
                'pnl_alert_threshold': 100.0
            }
        }
        self.load_config()
    
    def load_config(self):
        """Load configuration from file"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = self.default_config.copy()
            self.save_config()
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get(self, key, default=None):
        """Get configuration value"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            value = value.get(k, default)
            if value is None:
                return default
        return value
    
    def set(self, key, value):
        """Set configuration value"""
        keys = key.split('.')
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save_config()