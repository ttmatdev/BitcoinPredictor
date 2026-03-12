import configparser
import os

class ConfigHandler:
    """
    Handles loading and creation of configuration files for the application.
    This class reads from a .ini file to retrieve database connection settings.
    If the configuration file doesn't exist, it creates one with default values.
    """

    def __init__(self):
        """
        Initializes the ConfigHandler.
        Sets up the default database configuration and attempts to load or create the config file.
        """
        self.config = configparser.ConfigParser()
        self.config_file = self.get_config_path('config.ini')
        self.defaults = {
            'database': {
                'host': 'localhost',
                'user': 'root',
                'password': '',
                'database': 'bitcoin_predictions'
            }
        }
        self.load_or_create_config()

    def get_config_path(self, filename):
        """
        Returns the absolute path to the configuration file.

        Args:
            filename (str): The name of the configuration file.

        Returns:
            str: The full path to the configuration file.
        """
        base_path = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_path, filename)

    def load_or_create_config(self):
        """
        Loads the configuration file if it exists.
        If not, it creates a new configuration file with default settings.
        """
        if not os.path.exists(self.config_file):
            self.create_default_config()
        self.config.read(self.config_file)

    def create_default_config(self):
        """
        Creates a default configuration file with predefined database settings.
        """
        self.config['database'] = self.defaults['database']
        with open(self.config_file, 'w') as f:
            self.config.write(f)

    def get_db_config(self):
        """
        Retrieves the database configuration from the loaded configuration file.
        Falls back to default values if any setting is missing.

        Returns:
            dict: A dictionary containing database configuration parameters.
        """
        db_config = {}
        for key in ['host', 'user', 'password', 'database']:
            value = self.config.get('database', key, fallback='')
            db_config[key] = value if value else self.defaults['database'].get(key, '')
        return db_config
