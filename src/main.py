import os
import sys
import tkinter as tk

# Add the parent directory to the system path to allow relative imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.views.predictor_view import PredictorView
from src.controllers.predictor_controller import PredictorController

def main():
    """
    Entry point of the application.
    Initializes the main Tkinter window, sets up the controller and view, and starts the main loop.
    """
    root = tk.Tk()
    controller = PredictorController()
    app = PredictorView(root, controller)
    root.mainloop()

if __name__ == "__main__":
    main()
