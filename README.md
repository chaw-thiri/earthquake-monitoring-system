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

## Testing record 

### Main Dashboard
The dashboard displays real-time earthquake data with interactive controls, statistics, and visualizations.

### Interactive Map
Geographic visualization of earthquakes with color-coded markers for normal events and anomalies.

### Data Tables
Comprehensive tables showing all earthquake details including time, location, magnitude, depth, and anomaly status.

### Demonstration 
[Click to open in youtube ](https://youtube.com/shorts/vQ1T6nSw0_Q?feature=share)

## Data Source

This project uses the [USGS Earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/), which provides:
- Real-time earthquake data from around the world
- Historical earthquake records
- Magnitude, location, depth, and timing information
- GeoJSON format for easy integration




