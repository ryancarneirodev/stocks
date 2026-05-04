<p align="center">
  <img src="img/logo.png" alt="Logo" width="300">
</p>

<p align="center">
    <img src="https://pedroryandatadev.github.io/portfolio/badge/tech/streamlit-enabled.svg" alt="Streamlit Enabled">
    <img src="https://pedroryandatadev.github.io/portfolio/badge/tech/api-request.svg" alt="API Request">   
    <img src="https://pedroryandatadev.github.io/portfolio/badge/tech/python-38.svg" alt="Python Version">
    <img src="https://pedroryandatadev.github.io/portfolio/badge/tech/license-apache2.svg" alt="License Apache 2.0"><br>
    <a href="https://share.streamlit.io/user/pedroryandatadev"><img src="https://pedroryandatadev.github.io/portfolio/badge/profile/streamlit-profile.svg" alt="Profile Streamlit"/></a>
    <a href="https://www.figma.com/@pedroryandev"><img src="https://pedroryandatadev.github.io/portfolio/badge/profile/figma-profile.svg" alt="Profile Figma" /></a>
    <a href="https://github.com/pedroryandatadev"><img src="https://pedroryandatadev.github.io/portfolio/badge/profile/github-profile.svg" alt="Profile Github"/></a> 
</p>

The objective of this project is to retrieve data from companies in the stock market, visualize their performance, and calculate investment values according to defined specifications.

This project displays stock values and performance based on a specified time period.

It includes sections for value comparison, progress and comparison charts, as well as an investment calculator.

> [!IMPORTANT]
> The information displayed in this project comes from the APIs used and may not accurately reflect the real values of the financial market.

<p align="center">
  <img src="img/previews/preview-interface.png" alt="Interface do projeto" >
</p>

# API & Data

Two data sources were used: the `AlphaVantage` API to obtain stock data, and the `ExchangeRate-API` for currency data.

This project consumes data from third-party APIs. 
The code is MIT licensed, but the data displayed is 
subject to the terms of each provider:

- Market data: AlphaVantage Terms of Service
- Exchange rates: Exchangerate-API Terms of Service

You must obtain your own API keys and comply with 
each provider's terms independently.

- [AlphaVantage](https://www.alphavantage.co/documentation/) API Documentation

- [Exchangerate-API](https://www.exchangerate-api.com/docs/overview) Documentation


# Features

- Multi-language support
- Currency selector and converter
- Exchange rate viewer (currency)
- Stock input
- Start and end date selection
- Investment projection with percentage return and final value
- Lowest and highest price indicators
- Performance chart over time
- High and low comparison chart over time
<p align="center">
  <img src="img/previews/preview-fuction.png" alt="Funções" >
</p>

# Requirements

Installation of the required libraries for the project to run and their respective versions:

``` 

    pip install -r requirements.txt

```

# Project initialization

How to start the project: before getting started, make sure to verify your API keys to avoid potential errors.

```

    streamlit run Home.py

```
If you want to learn more or better understand how the project works—including the interface model, the cloud storage system used, and the library employed—check out the [Official Streamlit Documentation](https://docs.streamlit.io).

## License

```
Development and Design in 2025 by pedroryandatadev (Pedro Ryan)

This project is licensed under the MIT License. See the LICENSE file for more information.
```