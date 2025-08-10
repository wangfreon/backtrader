#!/usr/bin/env python
import argparse
import datetime
import random
import math

def generate_stock_data(ticker, fromdate, todate, outfile, start_price=100):
    """Generate realistic stock data"""
    
    current_date = fromdate
    price = start_price
    
    with open(outfile, 'w') as f:
        f.write('Date,Open,High,Low,Close,Volume,Adj Close\n')
        
        while current_date <= todate:
            # Skip weekends
            if current_date.weekday() < 5:
                open_price = price
                
                # Random walk with slight upward bias
                daily_return = random.gauss(0.0005, 0.02)  # 0.05% daily avg, 2% volatility
                close_price = price * (1 + daily_return)
                
                # High/Low based on intraday volatility
                intraday_range = abs(random.gauss(0, 0.01))
                high_price = max(open_price, close_price) * (1 + intraday_range)
                low_price = min(open_price, close_price) * (1 - intraday_range)
                
                # Volume with some randomness
                base_volume = 1000000
                volume = int(base_volume * random.uniform(0.5, 3.0))
                
                f.write(f'{current_date.strftime("%Y-%m-%d")},{open_price:.2f},{high_price:.2f},{low_price:.2f},{close_price:.2f},{volume},{close_price:.2f}\n')
                price = close_price
                
            current_date += datetime.timedelta(days=1)
    
    print(f"Generated stock data for {ticker} saved to {outfile}")

def parse_args():
    parser = argparse.ArgumentParser(description='Generate Stock Data')
    
    parser.add_argument('--ticker', required=True, help='Stock ticker symbol')
    parser.add_argument('--fromdate', required=True, help='Start date (YYYY-MM-DD)')
    parser.add_argument('--todate', required=True, help='End date (YYYY-MM-DD)')
    parser.add_argument('--outfile', required=True, help='Output CSV file')
    parser.add_argument('--startprice', type=float, default=100, help='Starting price')
    
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()
    
    try:
        fromdate = datetime.datetime.strptime(args.fromdate, '%Y-%m-%d').date()
        todate = datetime.datetime.strptime(args.todate, '%Y-%m-%d').date()
    except ValueError as e:
        print(f"Date format error: {e}")
        exit(1)
    
    generate_stock_data(args.ticker, fromdate, todate, args.outfile, args.startprice)
