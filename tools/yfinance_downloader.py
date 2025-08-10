#!/usr/bin/env python
import argparse
import datetime
import yfinance as yf

def download_yfinance_data(ticker, fromdate, todate, outfile):
    """Download Yahoo Finance data using yfinance"""
    
    try:
        # Create ticker object
        stock = yf.Ticker(ticker)
        
        # Download historical data
        data = stock.history(start=fromdate, end=todate)
        
        if data.empty:
            print(f"No data found for ticker {ticker}")
            return False
        
        # Reset index to get Date as column
        data.reset_index(inplace=True)
        
        # Format date column
        data['Date'] = data['Date'].dt.strftime('%Y-%m-%d')
        
        # Rename columns to match Yahoo CSV format
        data = data.rename(columns={
            'Open': 'Open',
            'High': 'High', 
            'Low': 'Low',
            'Close': 'Close',
            'Volume': 'Volume'
        })
        
        # Add Adj Close (yfinance Close is already adjusted)
        data['Adj Close'] = data['Close']
        
        # Select and reorder columns
        columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close']
        data = data[columns]
        
        # Save to CSV
        data.to_csv(outfile, index=False)
        
        print(f"Successfully downloaded {len(data)} rows for {ticker} to {outfile}")
        print(f"Date range: {data['Date'].iloc[0]} to {data['Date'].iloc[-1]}")
        return True
        
    except Exception as e:
        print(f"Error downloading data: {e}")
        return False

def parse_args():
    parser = argparse.ArgumentParser(description='Download Yahoo Finance Data using yfinance')
    
    parser.add_argument('--ticker', required=True, help='Stock ticker symbol')
    parser.add_argument('--fromdate', required=True, help='Start date (YYYY-MM-DD)')
    parser.add_argument('--todate', required=True, help='End date (YYYY-MM-DD)')
    parser.add_argument('--outfile', required=True, help='Output CSV file')
    
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()
    
    try:
        fromdate = datetime.datetime.strptime(args.fromdate, '%Y-%m-%d')
        todate = datetime.datetime.strptime(args.todate, '%Y-%m-%d')
    except ValueError as e:
        print(f"Date format error: {e}")
        exit(1)
    
    success = download_yfinance_data(args.ticker, fromdate, todate, args.outfile)
    exit(0 if success else 1)
