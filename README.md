# Forest Fire Prediction Application

A machine learning web application that predicts the area affected by forest fires for Bejaia and Sidi-Bel Abbes Regions based on environmental and meteorological factors.

## Live Demo

**Deployed Application:** 

## Features

- Predicts forest fire affected area in hectares using Ridge Linear Regression
- Interactive web interface for easy input of environmental parameters
- JSON API support for programmatic access
- Real-time predictions based on:
  - Temperature
  - Relative Humidity (RH)
  - Wind Speed (Ws)
  - Rainfall
  - Fine Fuel Moisture Code (FFMC)
  - Duff Moisture Code (DMC)
  - Initial Spread Index (ISI)
  - Region
  - Fire Weather Index Classes

## Technologies Used

- **Backend:** Flask (Python)
- **Machine Learning:** scikit-learn, Ridge Regression
- **Data Processing:** StandardScaler for feature normalization

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "forest fire app"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to `http://localhost:3000`

## API Usage

Send a POST request to `/` with JSON data:

```json
{
  "Temperature": 25.5,
  "RH": 65,
  "Ws": 10,
  "Rain": 0.0,
  "FFMC": 85,
  "DMC": 50,
  "ISI": 8,
  "Region": "1",
  "Classes": "0"
}
```

Response:
```json
{
  "prediction": 12.45,
  "fwi": 12.45,
  "message": "Predicted Area Affected by Forest Fire: 12.45 hectares"
}
```

## Project Structure

```
forest fire app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── model/                  # Trained models
│   ├── Ridge_linear_regression_model.pkl
│   └── scaler.pkl
└── templates/              # HTML templates
    └── home.html
```
