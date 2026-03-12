import joblib
import os
import logging

class ModelLoader:
    """
    Handles loading of a pre-trained machine learning model from disk using joblib.
    """

    @staticmethod
    def load_model(model_filename="gbr_model.pkl"):
        """
        Loads a machine learning model from the specified file.

        Args:
            model_filename (str): Name of the model file to load. Defaults to 'gbr_model.pkl'.

        Returns:
            Any: The deserialized machine learning model object.

        Raises:
            Exception: If the model file cannot be found or loaded.
        """
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            model_path = os.path.join(current_dir, model_filename)
            model = joblib.load(model_path)
            logging.info("Model loaded successfully.")
            return model
        except Exception as e:
            logging.error(f"Error while loading model: {e}")
            raise
