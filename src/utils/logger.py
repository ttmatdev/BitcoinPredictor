import logging
import os

def get_log_path():
    """
    Returns the full path to the log file located at the project root directory.

    Returns:
        str: The absolute path to 'app.log'.
    """
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(project_root, 'app.log')

def setup_logger():
    """
    Configures the logging settings for the application.
    Logs messages to 'app.log' with a specified format and INFO level by default.
    Also logs the startup message.
    """
    log_file = get_log_path()
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    logging.info('Application started')
