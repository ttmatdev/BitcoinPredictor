import pandas as pd
import logging

class PredictorService:
    """
    Provides services related to prediction using a machine learning model.
    It handles data preparation, model inference, and saving predictions to the database.
    """

    def __init__(self, model, database_manager):
        """
        Initializes the PredictorService with the given model and database manager.

        Args:
            model: The trained machine learning model used for making predictions.
            database_manager: Instance of DatabaseManager used to save predictions.
        """
        self.model = model
        self.database_manager = database_manager

    def predict(self, inputs):
        """
        Runs prediction on the given validated input data.

        Args:
            inputs (dict): Dictionary of validated input features.

        Returns:
            float: The predicted value from the model.

        Raises:
            Exception: If prediction fails due to data formatting or model error.
        """
        try:
            data = pd.DataFrame([[
                inputs['open'],
                inputs['market_cap'],
                inputs['buy'],
                inputs['sell'],
                inputs['sentiment'],
                inputs['7d_ma'],
                inputs['rsi']
            ]],
            columns=self.model.feature_names_in_)

            prediction = self.model.predict(data)[0]
            return prediction
        except Exception as e:
            logging.error(f"Prediction error: {str(e)}")
            raise

    def save_prediction(self, inputs, prediction):
        """
        Saves the input data and corresponding prediction result to the database.

        Args:
            inputs (dict): Validated input values used for the prediction.
            prediction (float): The predicted result from the model.
        """
        self.database_manager.save_prediction(inputs, prediction)
