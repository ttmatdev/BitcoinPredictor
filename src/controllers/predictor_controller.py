import logging

from src.utils.logger import setup_logger
from src.config.config_handler import ConfigHandler
from src.database.database_manager import DatabaseManager
from src.model.model_loader import ModelLoader
from src.services.predictor_service import PredictorService


class PredictorController:
    """
    Main controller class that coordinates prediction workflow.
    It handles configuration, database connection, model loading, input validation,
    prediction execution, and saving results to the database.
    """

    def __init__(self):
        """
        Initializes the PredictorController.
        Sets up logging, configuration handler, database connection, loads the model,
        and initializes the prediction service.
        """
        setup_logger()
        self.config_handler = ConfigHandler()
        db_config = self.config_handler.get_db_config()
        self.database_manager = DatabaseManager(db_config)

        self.model = ModelLoader.load_model()
        self.service = PredictorService(self.model, self.database_manager)

    def is_db_connected(self):
        """
        Checks if the database connection has been successfully established.

        Returns:
            bool: True if database is connected, False otherwise.
        """
        return self.database_manager.db_conn is not None

    def validate_inputs(self, raw_inputs):
        """
        Validates and sanitizes user inputs for the prediction model.
        Ensures all required fields are filled with valid and meaningful values.

        Args:
            raw_inputs (dict): Raw input values from the user interface or external source.

        Raises:
            ValueError: If any input is missing, non-numeric, out of valid range,
                        or does not follow logical constraints.

        Returns:
            dict: A dictionary of validated and properly typed input values.
        """
        fields_labels = {
            'open': "Opening price (USD)",
            'market_cap': "Market cap",
            'buy': "Buy sentiment",
            'sell': "Sell sentiment",
            'sentiment': "Sentiment (Buy - Sell)",
            '7d_ma': "7-Day Moving Average",
            'rsi': "RSI"
        }

        validated = {}
        for key, label in fields_labels.items():
            value_str = raw_inputs[key].strip().replace(" ", "").replace(",", ".")
            if not value_str:
                raise ValueError(f"{label} must be filled.")
            try:
                val = float(value_str)
            except ValueError:
                raise ValueError(f"{label} must be a number.")

            if key in ["open", "market_cap", "7d_ma"] and val < 0:
                raise ValueError(f"{label} must be positive.")
            if key in ["buy", "sell", "sentiment"]:
                if not val.is_integer():
                    raise ValueError(f"{label} must be an integer.")
                val_int = int(val)
                if not (0 <= val_int <= 100) and key in ["buy", "sell"]:
                    raise ValueError(f"{label} must be between 0 and 100.")
                if key == "sentiment":
                    validated[key] = val_int
                    continue
                validated[key] = val_int
                continue

            if key == "rsi":
                if not (0 <= val <= 100):
                    raise ValueError(f"{label} must be between 0 and 100.")

            validated[key] = val

        if validated["sentiment"] != (validated["buy"] - validated["sell"]):
            raise ValueError("'Sentiment' must be exactly equal to (Buy - Sell).")

        return validated

    def predict(self, validated_inputs):
        """
        Runs the prediction using the validated input values.

        Args:
            validated_inputs (dict): Inputs that have been validated and converted to correct types.

        Returns:
            float: The predicted value from the model.
        """
        return self.service.predict(validated_inputs)

    def save_prediction(self, validated_inputs, prediction):
        """
        Saves the prediction result along with input values to the database.

        Args:
            validated_inputs (dict): Validated input values.
            prediction (float): The predicted result.
        """
        self.service.save_prediction(validated_inputs, prediction)
