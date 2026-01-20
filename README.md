# Mini Disaster Alert System

A real-time earthquake monitoring and anomaly detection web application that visualizes seismic activity from around the world using the USGS Earthquake API.

![Python](https://img.shields.io/badge/python-3.14+-blue.svg)
![Django](https://img.shields.io/badge/django-6.0.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

### Real-Time Earthquake Data
- Fetches live earthquake data from the USGS (United States Geological Survey) API
- Customizable time range (1-30 days)
- Adjustable magnitude filtering (0-7)

### Anomaly Detection
- Statistical anomaly detection using IQR (Interquartile Range) method
- Configurable sensitivity levels
- Automatic flagging of unusual seismic events

### Interactive Visualizations
- **Line Chart**: Magnitude vs time with anomaly threshold visualization
- **Interactive Map**: Geographic display with clickable markers showing earthquake details
- **Data Tables**: Comprehensive tables for all earthquakes and detected anomalies

### Location Search
- Real-time search functionality to filter earthquakes by location
- Search by country, region, state, or city
- Live count updates

### Responsive Design
- Beautiful gradient UI with smooth animations
- Mobile-friendly responsive layout
- Real-time slider controls

## Technology Stack

- **Backend**: Django 6.0.1
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Visualization**:
  - Chart.js (time-series charts)
  - Leaflet.js (interactive maps)
- **Data Processing**: NumPy
- **API**: USGS Earthquake API

## Installation

### Prerequisites
- Python 3.14 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/mini_disaster_alert.git
cd mini_disaster_alert
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run database migrations:
```bash
python manage.py migrate
```

5. Start the development server:
```bash
python manage.py runserver
```

6. Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

## Usage

### Adjusting Parameters

**Days of Data Slider (1-30 days)**
- Controls how far back to search for earthquakes
- Example: Set to 7 to see earthquakes from the past week

**Minimum Magnitude Slider (0-7)**
- Filters out earthquakes below the specified magnitude
- Example: Set to 4.0 to only see significant earthquakes

**Anomaly Sensitivity Slider (0.5-3.0)**
- Controls strictness of anomaly detection
- Lower values = more sensitive (more anomalies detected)
- Higher values = stricter (only extreme outliers flagged)

### Location Search
- Type any location name in the search bar
- Examples: "Japan", "California", "Alaska", "Indonesia"
- Results update in real-time across all visualizations

### Interactive Map
- Click any marker to see detailed earthquake information
- Green markers = normal earthquakes
- Red markers = detected anomalies
- Map automatically zooms to fit all visible earthquakes

## How Anomaly Detection Works

The system uses the **IQR (Interquartile Range)** statistical method:

1. Calculate Q1 (25th percentile) and Q3 (75th percentile) of earthquake magnitudes
2. Compute IQR = Q3 - Q1
3. Set threshold = Q3 + k × IQR (where k is the sensitivity factor)
4. Flag earthquakes with magnitude > threshold as anomalies

This method is robust to outliers and adapts to the current data distribution.

## API Endpoints

### GET `/api/earthquakes/`

Fetch and analyze earthquake data.

**Query Parameters:**
- `days` (integer, default: 7): Number of days to look back (1-365)
- `min_magnitude` (float, default: 2.5): Minimum magnitude filter (0-10)
- `k` (float, default: 1.5): Anomaly sensitivity factor (0.1-10)

**Response:**
```json
{
  "earthquakes": [...],
  "anomalies": [...],
  "threshold": 5.2,
  "total_count": 321,
  "anomaly_count": 12
}
```

## Project Structure

```
mini_disaster_alert/
├── alerts/                      # Django app
│   ├── earthquake_service.py    # USGS API integration & anomaly detection
│   ├── views.py                 # API endpoints
│   ├── urls.py                  # URL routing
│   └── templates/
│       └── alerts/
│           └── index.html       # Main dashboard
├── disaster_alert/              # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Screenshots

### Main Dashboard
The dashboard displays real-time earthquake data with interactive controls, statistics, and visualizations.

### Interactive Map
Geographic visualization of earthquakes with color-coded markers for normal events and anomalies.

### Data Tables
Comprehensive tables showing all earthquake details including time, location, magnitude, depth, and anomaly status.

## Data Source

This project uses the [USGS Earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/), which provides:
- Real-time earthquake data from around the world
- Historical earthquake records
- Magnitude, location, depth, and timing information
- GeoJSON format for easy integration

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Email/SMS notifications for detected anomalies
- [ ] Historical data comparison
- [ ] Machine learning-based anomaly detection
- [ ] Export data to CSV/JSON
- [ ] User accounts and saved preferences
- [ ] Additional visualization types (heatmaps, 3D globe)
- [ ] Mobile app version

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- USGS for providing the comprehensive Earthquake API
- Chart.js for beautiful time-series visualizations
- Leaflet.js for interactive mapping capabilities
- OpenStreetMap contributors for map tiles

## Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with Django and passion for data visualization**
