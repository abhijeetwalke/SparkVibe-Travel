"""
Flight API integration module
Handles communication with flight search APIs
"""

import requests
import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AmadeusAPI:
    """Amadeus API client for flight search"""

    def __init__(self):
        self.api_key = os.getenv('AMADEUS_API_KEY')
        self.api_secret = os.getenv('AMADEUS_API_SECRET')
        self.base_url = "https://test.api.amadeus.com"  # Use test environment
        self.access_token = None

    def get_access_token(self) -> str:
        """Get OAuth access token from Amadeus"""
        if not self.api_key or not self.api_secret:
            logger.warning("Amadeus API credentials not found. Using mock data.")
            return None

        url = f"{self.base_url}/v1/security/oauth2/token"

        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }

        data = {
            'grant_type': 'client_credentials',
            'client_id': self.api_key,
            'client_secret': self.api_secret
        }

        try:
            response = requests.post(url, headers=headers, data=data)
            response.raise_for_status()

            token_data = response.json()
            self.access_token = token_data.get('access_token')
            return self.access_token

        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get access token: {e}")
            return None

    def search_flights(self, origin: str, destination: str, departure_date: str,
                      return_date: Optional[str] = None, adults: int = 1) -> List[Dict]:
        """Search for flights using Amadeus API"""

        if not self.access_token:
            self.get_access_token()

        if not self.access_token:
            logger.warning("No access token available. Using mock data.")
            return self._get_mock_flights(origin, destination)

        # Convert city names to IATA codes
        origin_code = self._get_airport_code(origin)
        destination_code = self._get_airport_code(destination)

        if not origin_code or not destination_code:
            logger.warning("Could not resolve airport codes. Using mock data.")
            return self._get_mock_flights(origin, destination)

        url = f"{self.base_url}/v2/shopping/flight-offers"

        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

        params = {
            'originLocationCode': origin_code,
            'destinationLocationCode': destination_code,
            'departureDate': departure_date,
            'adults': adults,
            'max': 10  # Limit results
        }

        if return_date:
            params['returnDate'] = return_date

        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()

            data = response.json()
            return self._parse_amadeus_response(data)

        except requests.exceptions.RequestException as e:
            logger.error(f"Flight search failed: {e}")
            return self._get_mock_flights(origin, destination)

    def _get_airport_code(self, city: str) -> Optional[str]:
        """Convert city name to IATA airport code"""
        # Simple mapping for common cities
        city_codes = {
            'san jose': 'SJC',
            'san jose, ca': 'SJC',
            'los angeles': 'LAX',
            'los angeles, ca': 'LAX',
            'new york': 'JFK',
            'new york, ny': 'JFK',
            'chicago': 'ORD',
            'chicago, il': 'ORD',
            'miami': 'MIA',
            'miami, fl': 'MIA',
            'seattle': 'SEA',
            'seattle, wa': 'SEA',
            'denver': 'DEN',
            'denver, co': 'DEN',
            'phoenix': 'PHX',
            'phoenix, az': 'PHX',
            'las vegas': 'LAS',
            'las vegas, nv': 'LAS',
            'boston': 'BOS',
            'boston, ma': 'BOS'
        }

        return city_codes.get(city.lower())

    def _parse_amadeus_response(self, data: Dict) -> List[Dict]:
        """Parse Amadeus API response into standardized format"""
        flights = []

        if 'data' not in data:
            return flights

        for offer in data['data']:
            try:
                # Get first itinerary (outbound)
                itinerary = offer['itineraries'][0]
                segment = itinerary['segments'][0]

                # Extract flight details
                airline_code = segment['carrierCode']
                airline_name = self._get_airline_name(airline_code)

                departure_time = segment['departure']['at']
                arrival_time = segment['arrival']['at']

                # Parse times
                dep_time = datetime.fromisoformat(departure_time.replace('Z', '+00:00'))
                arr_time = datetime.fromisoformat(arrival_time.replace('Z', '+00:00'))

                # Calculate duration
                duration = arr_time - dep_time
                duration_str = f"{duration.seconds // 3600}h {(duration.seconds % 3600) // 60}m"

                # Get price
                price = float(offer['price']['total'])

                # Determine stops
                stops = "Nonstop" if len(itinerary['segments']) == 1 else f"{len(itinerary['segments']) - 1} stop(s)"

                flight_info = {
                    'airline': airline_name,
                    'price': int(price),
                    'departure_time': dep_time.strftime('%I:%M %p'),
                    'arrival_time': arr_time.strftime('%I:%M %p'),
                    'duration': duration_str,
                    'stops': stops,
                    'booking_url': f"https://www.google.com/flights",  # Generic booking link
                    'source': 'Amadeus API'
                }

                flights.append(flight_info)

            except (KeyError, ValueError) as e:
                logger.error(f"Error parsing flight data: {e}")
                continue

        # Sort by price
        flights.sort(key=lambda x: x['price'])
        return flights

    def _get_airline_name(self, code: str) -> str:
        """Convert airline code to full name"""
        airline_names = {
            'AA': 'American Airlines',
            'DL': 'Delta Air Lines',
            'UA': 'United Airlines',
            'WN': 'Southwest Airlines',
            'B6': 'JetBlue Airways',
            'AS': 'Alaska Airlines',
            'F9': 'Frontier Airlines',
            'NK': 'Spirit Airlines',
            'G4': 'Allegiant Air'
        }

        return airline_names.get(code, f"{code} Airlines")

    def _get_mock_flights(self, origin: str, destination: str) -> List[Dict]:
        """Return mock flight data when API is not available"""
        mock_flights = [
            {
                "airline": "Southwest Airlines",
                "price": 89,
                "departure_time": "08:30 AM",
                "arrival_time": "09:45 AM",
                "duration": "1h 15m",
                "stops": "Nonstop",
                "booking_url": "https://www.southwest.com",
                "source": "Mock Data (API not configured)"
            },
            {
                "airline": "American Airlines",
                "price": 125,
                "departure_time": "10:15 AM",
                "arrival_time": "11:35 AM",
                "duration": "1h 20m",
                "stops": "Nonstop",
                "booking_url": "https://www.aa.com",
                "source": "Mock Data (API not configured)"
            },
            {
                "airline": "United Airlines",
                "price": 142,
                "departure_time": "02:45 PM",
                "arrival_time": "04:10 PM",
                "duration": "1h 25m",
                "stops": "Nonstop",
                "booking_url": "https://www.united.com",
                "source": "Mock Data (API not configured)"
            },
            {
                "airline": "Delta Air Lines",
                "price": 156,
                "departure_time": "06:20 PM",
                "arrival_time": "07:40 PM",
                "duration": "1h 20m",
                "stops": "Nonstop",
                "booking_url": "https://www.delta.com",
                "source": "Mock Data (API not configured)"
            },
            {
                "airline": "JetBlue Airways",
                "price": 98,
                "departure_time": "11:30 AM",
                "arrival_time": "12:50 PM",
                "duration": "1h 20m",
                "stops": "Nonstop",
                "booking_url": "https://www.jetblue.com",
                "source": "Mock Data (API not configured)"
            }
        ]

        return mock_flights


class FlightSearchAggregator:
    """Aggregates results from multiple flight search sources"""

    def __init__(self):
        self.amadeus = AmadeusAPI()

    def search_flights(self, origin: str, destination: str, departure_date: str,
                      return_date: Optional[str] = None, passengers: int = 1) -> List[Dict]:
        """Search flights across multiple sources"""

        all_flights = []

        # Search Amadeus
        amadeus_flights = self.amadeus.search_flights(
            origin, destination, departure_date, return_date, passengers
        )
        all_flights.extend(amadeus_flights)

        # TODO: Add more APIs here (Skyscanner, etc.)

        # Remove duplicates and sort by price
        unique_flights = self._remove_duplicates(all_flights)
        unique_flights.sort(key=lambda x: x['price'])

        return unique_flights

    def _remove_duplicates(self, flights: List[Dict]) -> List[Dict]:
        """Remove duplicate flights based on airline, time, and price"""
        seen = set()
        unique_flights = []

        for flight in flights:
            key = (flight['airline'], flight['departure_time'], flight['price'])
            if key not in seen:
                seen.add(key)
                unique_flights.append(flight)

        return unique_flights
