import sys
sys.path.insert(0, '/Users/chaw/programming/mini_disaster_alert')

import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'disaster_alert.settings')

import django
django.setup()

from alerts.earthquake_service import EarthquakeService

# Test the service
try:
    result = EarthquakeService.get_analyzed_data(days=7, min_magnitude=2.5, k=1.5)
    print("Success!")
    print(f"Total earthquakes: {result['total_count']}")
    print(f"Anomalies: {result['anomaly_count']}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
