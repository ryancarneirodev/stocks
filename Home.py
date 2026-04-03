from app.currency_api import get_currency, converted_currency
from app.stocks_api import get_stock_data
import streamlit as st
import json

st.set_page_config(page_title='Stocks', page_icon='img//icon-graf.ico', layout='wide')

# Function to load cached JSON (so as not to read the file on every click)
@st.cache_data
def load_translation():
    with open("utils/translation.json", "r", encoding="utf-8") as f:
        return json.load(f)
    
translation = load_translation()

# Initialize the default language in session state if not already set
if 'current_lang' not in st.session_state:
    st.session_state.current_lang = 'English'

def change_lang(new_lang):
    st.session_state.current_lang = new_lang

t = translation[st.session_state.current_lang]

# Page Sidebar (Currency)
with st.container():
    st.sidebar.image('img//logo.png')

    st.sidebar.title(t['conv_title'])

    # Get all available coins
    available_currencies = get_currency()

    # Selectbox for currency types and the value to be converted
    source_currency = st.sidebar.selectbox(t['source_currency'], available_currencies, index=available_currencies.index('USD'))
    target_currency = st.sidebar.selectbox(t['target_currency'], available_currencies, index=available_currencies.index('BRL'))
    value = st.sidebar.number_input(t['value_conv'], min_value=1.00, step=1.00)

    # Checkbox to display the exchange rate.
    show_rate = st.sidebar.checkbox(t['show_rate'])

    # Currency conversion button
    if st.sidebar.button(t['btn_conv']):
        converted_value, rate = converted_currency(value, source_currency, target_currency)

        if converted_value is not None:
            st.sidebar.success(f"{value:.2f} {source_currency} {t['equals']} {converted_value:.2f} {target_currency}")

            if show_rate:
                st.sidebar.info(f"{t['rate_info']} 1 {source_currency} = {rate:.2f} {target_currency}")
        else:
            st.sidebar.error(t['erro_currency'])

# Main interface (Stocks)
with st.container():
    col1, col2 = st.columns([6, 2])
    with col1:
        st.title(t['stock_title'])
    with col2:
        with st.popover('🌐 ' + t['lang']):
            for lang in translation.keys():
                # Checks if the language of the current button in the loop is the same as the one saved in the session_state to apply the corresponding visual style.
                type_btn = "primary" if lang == st.session_state.current_lang else "secondary"
                st.button(
                    lang, 
                    on_click=change_lang, 
                    args=(lang,), 
                    use_container_width=True,
                    type=type_btn  # Apply the visual style dynamically
                )

    st.write(t['desc_1'])
    st.write(t['desc_2'])

    col1, col2, col3 = st.columns([2, 1, 1])  
    # First line of inputs: ticker, start date, and end date.
    with col1:
        ticker = st.text_input(t['ticker_label'], 'AAPL')
    with col2:
        start_date = st.date_input(t['date_start'])
    with col3:
        end_date = st.date_input(t['date_end'])

    with col1:
        valor_inicial = st.number_input(t['invest_label'], min_value=1.00, step=1.00)

    # Checking if the necessary data has been filled in.
    if ticker and start_date and end_date:
        data, highest_value, lowest_value = get_stock_data(ticker, start_date, end_date, t)

        if data is not None and not data.empty:
            # Get the initial and final prices (first and last closing prices)
            initial_invested_amout = data['Close'].iloc[0]  # Price at the beginning
            final_invested_amount = data['Close'].iloc[-1]  # Price at the end

            # Calculating the return in percentage
            return_investment = (final_invested_amount - initial_invested_amout) / initial_invested_amout * 100

            # Calculation of the final value of the investment
            final_value = valor_inicial * (1 + return_investment / 100)

            # Displaying the return of the investment and final value next to the input for entering the value
            with col2:
                st.metric(label=t['invest_return'], value=f"{return_investment:.2f}%")
            with col3:
                st.metric(label=t['invest_final'], value=f"{final_value:.2f}")

            # Line for the highest and lowest price of the period
            with col1:
                st.metric(label=t['lowest_price'], value=f"{lowest_value:.2f}")
            with col3:
                st.metric(label=t['highest_price'], value=f"{highest_value:.2f}")

            # Line charts
            st.write(t['graf_closing'])
            st.line_chart(data['Close'])
            
            st.write(t['graf_peak'])
            st.line_chart(data[['Close', 'High', 'Low']])

        else:
            st.warning(t['erro_data'])