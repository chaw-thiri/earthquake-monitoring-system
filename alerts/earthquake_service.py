import requests
from datetime import datetime, timedelta
import numpy as np
from typing import List, Dict, Any


class EarthquakeService:
    """Service to fetch and analyze earthquake data from USGS API"""

    BASE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

    @staticmethod
    def fetch_earthquakes(days: int = 7, min_magnitude: float = 2.5) -> List[Dict[str, Any]]:
        """
        Fetch earthquake data from USGS API

        Args:
            days: Number of days to look back
            min_magnitude: Minimum magnitude to filter

        Returns:
            List of earthquake dictionaries
        """
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(days=days)

        params = {
            'format': 'geojson',
            'starttime': start_time.strftime('%Y-%m-%d'),
            'endtime': end_time.strftime('%Y-%m-%d'),
            'minmagnitude': min_magnitude,
            'orderby': 'time'
        }

        try:
            response = requests.get(EarthquakeService.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            earthquakes = []
            for feature in data.get('features', []):
                props = feature['properties']
                coords = feature['geometry']['coordinates']

                earthquakes.append({
                    'time': datetime.fromtimestamp(props['time'] / 1000),
                    'magnitude': props['mag'],
                    'location': props['place'],
                    'latitude': coords[1],
                    'longitude': coords[0],
                    'depth': coords[2],
                    'id': feature['id']
                })

            return earthquakes
        except requests.exceptions.RequestException as e:
            print(f"Error fetching earthquake data: {e}")
            return []

    @staticmethod
    def detect_anomalies(earthquakes: List[Dict[str, Any]], k: float = 1.5) -> List[Dict[str, Any]]:
        """
        Detect anomalies using IQR (Interquartile Range) method

        Args:
            earthquakes: List of earthquake dictionaries
            k: Sensitivity factor (higher = stricter, fewer anomalies)

        Returns:
            List of earthquakes with is_anomaly flag added
        """
        if len(earthquakes) < 4:
            # Not enough data for IQR calculation
            for eq in earthquakes:
                eq['is_anomaly'] = False
            return earthquakes

        # Extract magnitudes
        magnitudes = np.array([eq['magnitude'] for eq in earthquakes])

        # Calculate IQR
        q1 = np.percentile(magnitudes, 25)
        q3 = np.percentile(magnitudes, 75)
        iqr = q3 - q1

        # Calculate threshold
        threshold = q3 + k * iqr

        # Flag anomalies
        for eq in earthquakes:
            eq['is_anomaly'] = bool(eq['magnitude'] > threshold)
            eq['anomaly_threshold'] = float(threshold)

        return earthquakes

    @classmethod
    def get_analyzed_data(cls, days: int = 7, min_magnitude: float = 2.5, k: float = 1.5) -> Dict[str, Any]:
        """
        Fetch earthquake data and analyze for anomalies

        Args:
            days: Number of days to look back
            min_magnitude: Minimum magnitude to filter
            k: Anomaly sensitivity factor

        Returns:
            Dictionary with earthquakes and anomalies
        """
        earthquakes = cls.fetch_earthquakes(days, min_magnitude)
        earthquakes = cls.detect_anomalies(earthquakes, k)

        # Separate anomalies
        anomalies = [eq for eq in earthquakes if eq.get('is_anomaly', False)]
        anomalies.sort(key=lambda x: x['magnitude'], reverse=True)

        # Get threshold (if available)
        threshold = earthquakes[0]['anomaly_threshold'] if earthquakes else 0

        return {
            'earthquakes': earthquakes,
            'anomalies': anomalies,
            'threshold': threshold,
            'total_count': len(earthquakes),
            'anomaly_count': len(anomalies)
        }
