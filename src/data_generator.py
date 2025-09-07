"""Generate synthetic air quality time-series CSV for demo.

Usage:
    python data_generator.py --out ../data/synthetic_aq_data.csv --days 30
"""
import argparse
from datetime import datetime, timedelta
import random
import csv
def generate(out, days=30):
    start = datetime.now().replace(minute=0, second=0, microsecond=0) - timedelta(days=days-1)
    with open(out, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp','pm25','pm10','co','no2','so2','temperature','humidity','aqi'])
        for i in range(24*days):
            ts = start + timedelta(hours=i)
            pm25 = max(5, int(random.gauss(40,15)))
            pm10 = max(pm25, int(random.gauss(pm25*2,20)))
            co = round(max(0.05, random.gauss(0.8,0.25)),2)
            no2 = max(3, int(random.gauss(30,10)))
            so2 = max(1, int(random.gauss(8,3)))
            temp = round(random.gauss(27,4),1)
            hum = round(random.gauss(60,8),1)
            aqi = int(0.6*pm25 + 0.2*pm10 + 30*(co) + 0.1*no2 + 0.1*so2)
            writer.writerow([ts.isoformat(),pm25,pm10,co,no2,so2,temp,hum,aqi])

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', default='../data/synthetic_aq_data.csv')
    parser.add_argument('--days', type=int, default=30)
    args = parser.parse_args()
    generate(args.out, args.days)