README
Project name: BitcoinPredictor
Completion Date: April 2025

Installation Instructions:

1. Download the project source code as an archive from moodle.
2. Ensure Python is installed on your system.
3. Install MySQL Server and MySQL WorkBench
4. Open the configuration file (config.ini) in located in \src\config and update the database connection parameters:
   - host
   - username
   - password
   - database name
5. Open MySQL Workbench and open createscript.sql, change database name to the one you used in src\config.ini file.
6. Run SQL script.
7. Open a Command Prompt in your project directory.
8. Use these commands to create a virtual environment:
   > python -m venv .venv
   > .venv\Scripts\activate
8. Install required packages:
   > pip install -r requirements.txt
9. Run the application by executing:
   > python src\main.py

Features:

WARNING : Whole Numbers: Do not include thousand separators - Example: Use 123123123 instead of 123,123,123.
	  Decimal Numbers: A comma is acceptable for the fractional part - Example: 123,45 or 123.45 is allowed.

- Bitcoin Price Prediction:
  • Enter the required values (opening price, market cap, buy and sell sentiment, calculated sentiment, 7-day moving average, RSI).
  • Click "CALCULATE PREDICTION" to obtain the predicted Bitcoin price.

- 7-Day Moving Average Calculator:
  • Input 7 closing prices.
  • Click "CALCULATE" to compute the 7-day moving average.

- Help:
  • Access the help window to view detailed explanations for each input field.

For more information, please refer to the documentation located in the \doc folder.
