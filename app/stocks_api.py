import requests
from dotenv import load_dotenv
import os
import pandas as pd
import datetime
import streamlit as st

# Load API key
def load_config():
    if 'api' in st.secrets:
        config = {
            'get_alpha_vantage_key': st.secrets['api']['get_alpha_vantage_key']
        }
    else:
        load_dotenv()
        config = {
            'get_alpha_vantage_key': os.getenv('get_alpha_vantage_key')
        }
    return config

config = load_config()
get_alpha_vantage_key = config['get_alpha_vantage_key']

# Function to obtain monthly data.
def get_stock_data(ticker, start_date, end_date, t):
    url = (
        f'https://www.alphavantage.co/query?function=TIME_SERIES_MONTHLY&symbol={ticker}&apikey={get_alpha_vantage_key}&datatype=json'
    )
    
    resposta = requests.get(url)
    
    if resposta.status_code == 200:
        data = resposta.json()

        if 'Monthly Time Series' in data:
            series_mensais = data['Monthly Time Series']

            # Date conversion
            start_date_dt = datetime.datetime.strptime(str(start_date), "%Y-%m-%d")
            end_date_dt = datetime.datetime.strptime(str(end_date), "%Y-%m-%d")

            # Filter data within the date range
            filtered_date = {
                data: info
                for data, info in series_mensais.items()
                if start_date_dt <= datetime.datetime.strptime(data, "%Y-%m-%d") <= end_date_dt
            }

            if filtered_date:
                df = pd.DataFrame.from_dict(filtered_date, orient='index')
                df.index = pd.to_datetime(df.index)
                df = df.sort_index()

                # Rename columns for more readable names
                df = df.rename(columns={
                    '1. open': 'Open',
                    '2. high': 'High',
                    '3. low': 'Low',
                    '4. close': 'Close',
                    '5. volume': 'Volume'
                })

                # Convert price columns to float
                df[['Open', 'High', 'Low', 'Close']] = df[['Open', 'High', 'Low', 'Close']].astype(float)
                df['Volume'] = df['Volume'].astype(int)

                # Calculates the highest and lowest values ​​for the period.
                highest_value = df['High'].max()
                lowest_value = df['Low'].min()

                return df, highest_value, lowest_value
            else:
                st.error(t['erro_filter_data'])
                return None, None, None

        else:
            st.error(t['erro_ticker'])
            return None, None, None

    else:
        st.error(t['erro_api'])
        return None, None, None