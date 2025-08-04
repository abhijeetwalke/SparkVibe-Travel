"""
Flight Price Finder - Main Application
A web application to find the best air ticket prices between US airports.
"""

import streamlit as st
import requests
import json
from datetime import datetime, timedelta
import pandas as pd
import re

# Page configuration
st.set_page_config(
    page_title="SparkVibe Travel",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .search-container {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .result-card {
        background-color: white;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f77b4;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# California airports data
CA_AIRPORTS = {
    "LAX - Los Angeles International": "LAX",
    "SFO - San Francisco International": "SFO",
    "SAN - San Diego International": "SAN",
    "SJC - San Jose International": "SJC",
    "OAK - Oakland International": "OAK",
    "BUR - Hollywood Burbank": "BUR",
    "LGB - Long Beach": "LGB",
    "SMF - Sacramento International": "SMF",
    "ONT - Ontario International": "ONT",
    "PSP - Palm Springs International": "PSP",
    "FAT - Fresno Yosemite International": "FAT",
    "SBA - Santa Barbara Municipal": "SBA",
    "MOD - Modesto City-County": "MOD",
    "STS - Charles M. Schulz Sonoma County": "STS",
    "MRY - Monterey Regional": "MRY"
}

def main():
    # Initialize session state for airport selections
    if 'origin_index' not in st.session_state:
        st.session_state.origin_index = 3  # Default to SJC
    if 'destination_index' not in st.session_state:
        st.session_state.destination_index = 0  # Default to LAX

    # Header
    st.markdown('<h1 class="main-header">✈️ SparkVibe Travel</h1>', unsafe_allow_html=True)
    st.markdown("Find the best flight deals between California airports")

    # Search form
    with st.container():
        st.markdown('<div class="search-container">', unsafe_allow_html=True)

        col1, col_swap, col2, col3 = st.columns([2, 0.3, 2, 1])

        with col1:
            origin_display = st.selectbox("From", list(CA_AIRPORTS.keys()), index=st.session_state.origin_index)
            origin = CA_AIRPORTS[origin_display]
            departure_date = st.date_input("Departure Date", value=datetime.now() + timedelta(days=1), format="MM/DD/YYYY")

        with col_swap:
            st.markdown("<br>", unsafe_allow_html=True)  # Add some spacing
            if st.button("⇄", help="Swap airports"):
                # Swap the indices
                st.session_state.origin_index, st.session_state.destination_index = st.session_state.destination_index, st.session_state.origin_index
                st.rerun()

        with col2:
            destination_display = st.selectbox("To", list(CA_AIRPORTS.keys()), index=st.session_state.destination_index)
            destination = CA_AIRPORTS[destination_display]
            return_date = st.date_input("Return Date (Optional)", value=None, format="MM/DD/YYYY")

        with col3:
            passengers = st.selectbox("Passengers", [1, 2, 3, 4, 5, 6], index=0)
            search_button = st.button("🔍 Search Flights", type="primary")

        st.markdown('</div>', unsafe_allow_html=True)

    # Search results
    if search_button:
        if origin and destination:
            with st.spinner("Searching for the best flight deals..."):
                results = search_flights(origin, destination, departure_date, return_date, passengers)
                display_results(results)
        else:
            st.error("Please enter both departure and destination cities.")

def search_flights(origin, destination, departure_date, return_date=None, passengers=1):
    """
    Search for flights using multiple APIs/sources
    For now, we'll use mock data until we integrate real APIs
    """

    # Mock flight data - in production, this would call real APIs
    mock_flights = [
        {
            "airline": "Southwest Airlines",
            "price": 89,
            "departure_time": "08:30 AM",
            "arrival_time": "09:45 AM",
            "duration": "1h 15m",
            "stops": "Nonstop",
            "booking_url": "https://www.southwest.com",
            "source": "Southwest.com"
        },
        {
            "airline": "American Airlines",
            "price": 125,
            "departure_time": "10:15 AM",
            "arrival_time": "11:35 AM",
            "duration": "1h 20m",
            "stops": "Nonstop",
            "booking_url": "https://www.aa.com",
            "source": "American Airlines"
        },
        {
            "airline": "United Airlines",
            "price": 142,
            "departure_time": "02:45 PM",
            "arrival_time": "04:10 PM",
            "duration": "1h 25m",
            "stops": "Nonstop",
            "booking_url": "https://www.united.com",
            "source": "United.com"
        },
        {
            "airline": "Delta Air Lines",
            "price": 156,
            "departure_time": "06:20 PM",
            "arrival_time": "07:40 PM",
            "duration": "1h 20m",
            "stops": "Nonstop",
            "booking_url": "https://www.delta.com",
            "source": "Delta.com"
        },
        {
            "airline": "JetBlue Airways",
            "price": 98,
            "departure_time": "11:30 AM",
            "arrival_time": "12:50 PM",
            "duration": "1h 20m",
            "stops": "Nonstop",
            "booking_url": "https://www.jetblue.com",
            "source": "JetBlue.com"
        }
    ]

    # Sort by price
    mock_flights.sort(key=lambda x: x['price'])

    return mock_flights

def display_results(flights):
    """Display flight search results"""

    if not flights:
        st.warning("No flights found for your search criteria.")
        return

    st.success(f"Found {len(flights)} flights!")

    # Best deal highlight
    best_deal = flights[0]
    st.markdown("### 🏆 Best Deal")

    col1, col2, col3, col4 = st.columns([3, 2, 2, 2])

    with col1:
        st.markdown(f"**{best_deal['airline']}**")
        st.markdown(f"{best_deal['departure_time']} → {best_deal['arrival_time']}")
        st.markdown(f"Duration: {best_deal['duration']} | {best_deal['stops']}")

    with col2:
        st.markdown(f"### ${best_deal['price']}")
        st.markdown("per person")

    with col3:
        st.markdown(f"**Source:** {best_deal['source']}")

    with col4:
        st.link_button("Book Now", best_deal['booking_url'])

    st.divider()

    # All results
    st.markdown("### All Flight Options")

    for i, flight in enumerate(flights):
        with st.container():
            st.markdown('<div class="result-card">', unsafe_allow_html=True)

            col1, col2, col3, col4, col5 = st.columns([3, 2, 2, 2, 1])

            with col1:
                st.markdown(f"**{flight['airline']}**")
                st.markdown(f"{flight['departure_time']} → {flight['arrival_time']}")
                st.markdown(f"{flight['duration']} | {flight['stops']}")

            with col2:
                if i == 0:
                    st.markdown(f"### 💰 ${flight['price']}")
                else:
                    st.markdown(f"### ${flight['price']}")
                st.markdown("per person")

            with col3:
                st.markdown(f"**Source:** {flight['source']}")

            with col4:
                price_diff = flight['price'] - flights[0]['price']
                if price_diff == 0:
                    st.markdown("**Best Price!** 🎯")
                else:
                    st.markdown(f"+${price_diff} vs best")

            with col5:
                st.link_button("Book", flight['booking_url'])

            st.markdown('</div>', unsafe_allow_html=True)

# Sidebar with additional information
with st.sidebar:
    st.markdown("### About")
    st.markdown("This app searches multiple airlines and travel sites to find you the best flight deals.")

    st.markdown("### Features")
    st.markdown("- Real-time price comparison")
    st.markdown("- Multiple airline sources")
    st.markdown("- Direct booking links")
    st.markdown("- Best deal highlighting")

    st.markdown("### Tips")
    st.markdown("- Book flights 2-8 weeks in advance for best prices")
    st.markdown("- Tuesday and Wednesday are often cheaper")
    st.markdown("- Clear your browser cookies before booking")

if __name__ == "__main__":
    main()
