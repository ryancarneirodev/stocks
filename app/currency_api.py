import requests
from dotenv import load_dotenv
import os
import streamlit as st

# Function to load API settings
# Check if the application is running on Streamlit Cloud or locally.
def load_config():
    
    if 'api' in st.secrets:
        # Running on Streamlit Cloud (st.secrets has the [api] section)
        config = {
            'get_currency_key': st.secrets['api']['get_currency_key'], # Key for the API to fetch available currencies registered in secrets
            'converted_currency_key': st.secrets['api']['converted_currency_key'] # Key for the API to convert currencies registered in secrets
        }
    else:
        # Running locally (loads from .env)
        load_dotenv()
        config = {
            'get_currency_key': os.getenv('get_currency_key'), # Key for the API to fetch available currencies
            'converted_currency_key': os.getenv('converted_currency_key') # Key for the API to convert currencies
        }
    
    return config

config = load_config()

get_currency_key = config['get_currency_key']
converted_currency_key = config['converted_currency_key']

# Function to fetch all available currencies from the API for more choice
def get_currency():
    url = get_currency_key
    resposta = requests.get(url)
    
    if resposta.status_code == 200:
        data = resposta.json()
        return list(data['rates'].keys())  # Returns all available currencies
    else:
        return ['USD', 'EUR', 'BRL']  # Default fallback
    
# Function to convert currency
def converted_currency(value, source_currency, target_currency):
    url = f'{converted_currency_key}{source_currency.upper()}'
    resposta = requests.get(url)
    
    if resposta.status_code != 200:
        return None, None
    
    data_currency = resposta.json()

    if target_currency.upper() in data_currency['rates']:
        rate = data_currency['rates'][target_currency.upper()] # Get the exchange rate.
        converted_value = value * rate # Calculate the converted value.
        return round(converted_value, 2), rate
    else:
        return None, None
