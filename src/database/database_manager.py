import mysql.connector
from mysql.connector import Error
import logging

class DatabaseManager:
    """
    Manages the connection to a MySQL database and provides functionality to create tables
    and store prediction data.

    This version includes explicit conversion of input values for integer fields (buy, sell, sentiment)
    using int(float(...)). This is done to ensure that any values (even if they are of type numpy.float64 or
    strings representing floats) are converted to native Python int types before being stored in the database.
    """

    def __init__(self, db_config):
        """
        Initializes the DatabaseManager with the given database configuration and
        attempts to establish a connection.

        Args:
            db_config (dict): Dictionary containing database connection parameters.
        """
        self.db_config = db_config
        self.db_conn = None
        self.connect()

    def connect(self):
        """
        Establishes a connection to the MySQL database using the provided configuration.
        If the connection is successful, it ensures the predictions table exists.
        """
        try:
            self.db_conn = mysql.connector.connect(
                host=self.db_config['host'],
                user=self.db_config['user'],
                password=self.db_config['password'],
                database=self.db_config['database']
            )
            logging.info('Connected to MySQL database')
            self.create_table_if_not_exists()
        except Error as e:
            logging.error(f"Database connection error: {e}")
            self.db_conn = None

    def create_table_if_not_exists(self):
        """
        Creates the 'predictions' table if it does not already exist.
        The table is used to store input data along with the model's predictions.
        The schema uses DECIMAL types for financial data and INT for sentiment values.
        """
        create_table_query = """
        CREATE TABLE IF NOT EXISTS predictions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            open_price DECIMAL(20, 2),
            market_cap DECIMAL(30, 2),
            buy_sentiment INT,
            sell_sentiment INT,
            sentiment INT,
            moving_avg_7d DECIMAL(20, 2),
            rsi DECIMAL(5, 2),
            prediction DECIMAL(20, 2),
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        try:
            cursor = self.db_conn.cursor()
            cursor.execute(create_table_query)
            self.db_conn.commit()
            logging.info('Table created or already exists')
        except Error as e:
            logging.error(f"Error creating table: {e}")

    def save_prediction(self, inputs, prediction):
        """
        Saves the prediction along with the input values into the database.

        Args:
            inputs (dict): Dictionary containing validated input values. Expected keys:
                           'open', 'market_cap', 'buy', 'sell', 'sentiment', '7d_ma', 'rsi'
            prediction (float): The predicted result to store.

        This method ensures that all values are converted to native Python types corresponding
        to the database schema. For 'buy', 'sell', and 'sentiment', conversion is performed using
        int(float(...)) to handle cases where the inputs might be of type numpy.float64 or a string
        representing a float, thus ensuring compatibility with the INT type in the database.
        """
        if self.db_conn is None:
            logging.warning("Skipped saving to database (no connection)")
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("""
                INSERT INTO predictions 
                (open_price, market_cap, buy_sentiment, sell_sentiment, sentiment, moving_avg_7d, rsi, prediction)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                float(inputs['open']),
                float(inputs['market_cap']),
                int(float(inputs['buy'])),
                int(float(inputs['sell'])),
                int(float(inputs['sentiment'])),
                float(inputs['7d_ma']),
                float(inputs['rsi']),
                float(prediction)
            ))
            self.db_conn.commit()
            logging.info("Prediction saved to database")
        except Error as e:
            logging.error(f"Error saving prediction to DB: {str(e)}")

    def close_connection(self):
        """
        Closes the database connection if it is open.
        """
        if self.db_conn is not None:
            self.db_conn.close()
            logging.info("Database connection closed")
