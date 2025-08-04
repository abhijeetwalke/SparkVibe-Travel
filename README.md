# Travel - Flight Price Finder

A Python web application that helps you find the best air ticket prices between cities using real-time flight data.

## Features

- Search for flights between any two cities
- Compare prices from multiple airlines
- View flight details including duration, stops, and departure times
- Clean, user-friendly web interface built with Streamlit
- Real-time data from Amadeus API

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get API Credentials

1. Sign up for a free account at [Amadeus for Developers](https://developers.amadeus.com/)
2. Create a new application to get your API key and secret
3. Copy `.env.example` to `.env` and add your credentials:

```bash
cp .env.example .env
```

Edit `.env` file:
```
AMADEUS_API_KEY=your_actual_api_key_here
AMADEUS_API_SECRET=your_actual_api_secret_here
```

### 3. Run the Application

```bash
streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Enter your departure city (e.g., "San Jose")
2. Enter your destination city (e.g., "Los Angeles")
3. Select your departure date
4. Click "Search Flights" to see available options
5. Browse results showing prices, airlines, and flight details

## API Information

This project uses the Amadeus API which provides:
- Real-time flight search data
- Comprehensive airline coverage
- Reliable and stable service
- Free tier available for development

## Example Searches

- San Jose to Los Angeles
- New York to Miami
- Chicago to Seattle
- Any city pair worldwide

## Troubleshooting

- Make sure your API credentials are correct in the `.env` file
- Check that all dependencies are installed
- Ensure you have an active internet connection
- Verify city names are spelled correctly
