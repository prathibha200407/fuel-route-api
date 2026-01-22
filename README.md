# Fuel Route Optimization API 🚗⛽

## Overview
This Django REST API:
- Finds the driving route between two locations
- Calculates fuel required assuming 10 miles per gallon
- Estimates total fuel cost using real fuel price data
- Suggests optimal fuel stops based on lowest prices
- Supports a maximum vehicle range of 500 miles

## Tech Stack
- Django 5
- Django REST Framework
- OpenRouteService API
- Pandas
- Python Requests

## How to Run

1. Clone or download the project
2. Create virtual environment
3. Install dependencies:
```bash
pip install -r requirements.txt



Create a .env file and add:

ORS_API_KEY=your_openrouteservice_api_key


Run server:

python manage.py runserver