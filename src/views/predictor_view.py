import os
import tkinter as tk
from tkinter import ttk
import pandas as pd
import threading
import logging

from src.views.help_window import HelpWindow
from src.views.links_window import links_window
from src.views.moving_average_calculator import MovingAverageCalculator


class PredictorView:
    """
    Graphical User Interface (GUI) for the Bitcoin price prediction application.
    Handles user input, displays predictions, and connects to helper views such as Help, Links,
    and the 7-Day Moving Average (7MA) calculator.
    """

    def __init__(self, root, controller):
        """
        Initializes the main application window and its UI components.

        Args:
            root (tk.Tk): The root Tkinter window.
            controller: The controller that handles prediction logic and database operations.
        """
        self.root = root
        self.controller = controller

        # Set up the main window properties.
        self.root.title("Bitcoin Price Prediction")
        self.root.geometry("1000x850")
        self.root.configure(bg="#1E1E1E")

        # Bind the window close event to on_closing to ensure the database connection is closed.
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # Set the application icon.
        script_dir = os.path.dirname(os.path.abspath(__file__))
        icon_path = os.path.join(script_dir, "IconBTC.png")
        icon = tk.PhotoImage(file=icon_path)
        self.root.iconphoto(True, icon)

        # Define theme colors for a sleek modern dark mode.
        self.bg_dark = "#121212"       # Deep dark for window background
        self.bg_card = "#1E1E1E"       # Slightly lighter dark for card/form areas
        self.bg_hover = "#2B2B2B"      # Lighter surface for hover/active states
        self.bitcoin_orange = "#F7931A"
        self.text_primary = "#FFFFFF"
        self.text_secondary = "#B0B0B0"

        # Configure styles.
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.configure_styles()

        # Create main frame with deep dark background.
        self.main_frame = tk.Frame(self.root, bg=self.bg_dark)
        self.main_frame.pack(fill="both", expand=True)

        # Create the main content and overlay.
        self.create_main_content()
        self.create_overlay()

    def on_closing(self):
        """
        Handles the closing of the main window.
        Closes the database connection and destroys the main window.
        """
        self.controller.database_manager.close_connection()
        self.root.destroy()

    def configure_styles(self):
        """
        Configures the styles used across the interface for buttons, entries, and progress bars.
        """
        # Base style
        self.style.configure(".", background=self.bg_dark, foreground=self.text_primary, font=("Segoe UI", 12))
        
        # Modern Flat Buttons
        self.style.configure("Overlay.TButton", font=("Segoe UI", 12, "bold"),
                             foreground="#121212", background=self.bitcoin_orange, padding=8, relief="flat")
        self.style.map("Overlay.TButton", background=[("active", "#ff9f33")])
        
        self.style.configure("Predict.TButton", font=("Segoe UI", 13, "bold"),
                             foreground="#121212", background=self.bitcoin_orange, padding=8, relief="flat")
        self.style.map("Predict.TButton", background=[("active", "#ff9f33")])
        
        # Progress and Entry
        self.style.configure("TProgressbar", troughcolor=self.bg_hover,
                             background=self.bitcoin_orange, bordercolor=self.bg_dark)
        
        # Subtle dark entries
        self.style.configure("TEntry", fieldbackground=self.bg_hover, foreground=self.text_primary, 
                             bordercolor=self.bg_card, darkcolor=self.bg_hover, lightcolor=self.bg_hover)

    def create_overlay(self):
        """
        Creates an overlay displayed at startup with important information for the user.
        """
        self.overlay = tk.Frame(self.root, bg=self.bg_dark)
        self.overlay.place(x=0, y=0, relwidth=1, relheight=1)
        self.overlay.lift()
        self.overlay.grab_set()

        # Modal-like container
        container = tk.Frame(self.overlay, bg=self.bg_card, bd=1, relief="ridge")
        container.place(relx=0.5, rely=0.5, anchor="center")
        
        # Padding inside the modal card
        padding_frame = tk.Frame(container, bg=self.bg_card, padx=40, pady=40)
        padding_frame.pack()

        title_label = tk.Label(
            padding_frame,
            text="\u26a0\ufe0f IMPORTANT NOTICE",
            font=("Segoe UI", 24, "bold"),
            fg=self.bitcoin_orange,
            bg=self.bg_card
        )
        title_label.pack(pady=(0, 20))

        info_text = (
            "This application uses a predictive model trained on historical data from the last 2500 days.\n\n"
            "• The results are for informational purposes only\n"
            "• They do not constitute financial advice\n"
            "• Unrealistic inputs may lead to inaccurate predictions"
        )

        info_label = tk.Label(
            padding_frame,
            text=info_text,
            font=("Segoe UI", 14),
            fg=self.text_secondary,
            bg=self.bg_card,
            justify="left",
            wraplength=500
        )
        info_label.pack(pady=10)

        button_continue = ttk.Button(
            padding_frame,
            text="I understand and want to continue",
            style="Overlay.TButton",
            command=self.hide_overlay
        )
        button_continue.pack(pady=(30, 0))

    def hide_overlay(self):
        """
        Destroys the overlay and enables interaction with the main application window.
        """
        self.overlay.grab_release()
        self.overlay.destroy()

    def create_main_content(self):
        """
        Creates the main prediction form, including input fields, buttons, result label, and database status.
        """
        container = tk.Frame(self.main_frame, bg=self.bg_dark)
        container.pack(expand=True)

        title = tk.Label(
            container,
            text="BITCOIN PRICE PREDICTOR",
            font=("Segoe UI", 28, "bold"),
            fg=self.bitcoin_orange,
            bg=self.bg_dark
        )
        title.pack(pady=(20, 20))

        # A modern card for the entries
        card_bg = tk.Frame(container, bg=self.bg_card, bd=0)
        card_bg.pack(pady=15, padx=20, fill="x")
        
        # Inner padding for the form
        form_frame = tk.Frame(card_bg, bg=self.bg_card, padx=30, pady=25)
        form_frame.pack()

        self.entries = {}
        fields = [
            ("Opening price (USD):", "open"),
            ("Market cap:", "market_cap"),
            ("Buy sentiment (0-100):", "buy"),
            ("Sell sentiment (0-100):", "sell"),
            ("Sentiment:", "sentiment"),
            ("7-Day Moving Avg:", "7d_ma"),
            ("RSI (0-100):", "rsi")
        ]

        # Create form fields.
        for i, (label_text, key) in enumerate(fields):
            lbl = tk.Label(
                form_frame,
                text=label_text,
                font=("Segoe UI", 12, "bold"),
                fg=self.text_secondary,
                bg=self.bg_card
            )
            lbl.grid(row=i, column=0, sticky="e", padx=(10, 15), pady=8)

            ent = ttk.Entry(form_frame, style="TEntry", font=("Segoe UI", 14), width=28)
            ent.grid(row=i, column=1, sticky="w", padx=(5, 10), pady=8)
            self.entries[key] = ent

            # Add a COUNT button for the 'sentiment' field.
            if key == "sentiment":
                count_btn = ttk.Button(
                    form_frame,
                    text="MATCH",
                    width=8,
                    command=self.fill_sentiment
                )
                count_btn.grid(row=i, column=2, sticky="w", padx=(5, 10), pady=8)

        # Button to trigger prediction.
        predict_button = ttk.Button(
            container,
            text="CALCULATE PREDICTION",
            style="Predict.TButton",
            command=self.start_prediction
        )
        predict_button.pack(pady=(10, 20))

        button_frame = tk.Frame(container, bg=self.bg_dark)
        button_frame.pack(pady=10)

        # Configure button frame grid.
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        button_frame.columnconfigure(2, weight=1)

        calc_7ma_button = ttk.Button(
            button_frame,
            text="CALCULATE 7MA",
            command=self.open_7ma_window
        )
        calc_7ma_button.grid(row=0, column=0, padx=8, pady=5)

        help_button = ttk.Button(
            button_frame,
            text="HELP",
            command=self.open_help_window
        )
        help_button.grid(row=0, column=1, padx=8, pady=5)

        links_button = ttk.Button(
            button_frame,
            text="LINKS",
            command=self.open_links_window
        )
        links_button.grid(row=0, column=2, padx=8, pady=5)

        # Create the result display frame. Keep it flat and modern.
        # Create the result display frame. Keep it flat and modern.
        # We pack it permanently with an initial empty string so it takes up space and avoids shifting UI
        self.result_frame = tk.Frame(container, bg=self.bg_hover, bd=0, height=60)
        self.result_frame.pack_propagate(False) # Prevents frame from shrinking to 0 when empty
        self.result_frame.pack(pady=15, fill="x", padx=100)
        
        self.result_label = tk.Label(
            self.result_frame,
            text="",
            font=("Segoe UI", 16, "bold"),
            fg=self.bitcoin_orange,
            bg=self.bg_hover,
            wraplength=450
        )
        self.result_label.pack(expand=True)

        # Show database connection status softly.
        db_status = "Connected to database" if self.controller.is_db_connected() else "Not connected to database"
        status_color = "#03DAC6" if self.controller.is_db_connected() else self.text_secondary
        self.db_status_label = tk.Label(
            container,
            text=db_status,
            font=("Segoe UI", 10),
            fg=status_color,
            bg=self.bg_dark
        )
        self.db_status_label.pack(pady=15, side="bottom")

    def open_7ma_window(self):
        """
        Opens the 7-Day Moving Average calculator window.
        """
        MovingAverageCalculator(self.root)

    def open_help_window(self):
        """
        Opens the Help window that explains all input fields.
        """
        HelpWindow(self.root)

    def open_links_window(self):
        """
        Opens the Helpful Links window with external resources.
        """
        links_window(self.root)

    def fill_sentiment(self):
        """
        Calculates and fills the 'sentiment' field as (buy - sell).
        Ensures that both Buy and Sell fields are integers before calculation.
        """
        try:
            buy_str = self.entries['buy'].get().strip().replace(" ", "").replace(",", "")
            sell_str = self.entries['sell'].get().strip().replace(" ", "").replace(",", "")
            buy_val = float(buy_str)
            sell_val = float(sell_str)

            if not buy_val.is_integer() or not sell_val.is_integer():
                raise ValueError("Buy and Sell must be integers.")

            sentiment = int(buy_val - sell_val)
            self.entries['sentiment'].delete(0, tk.END)
            self.entries['sentiment'].insert(0, str(sentiment))
        except Exception as e:
            self.show_error(f"Invalid Buy or Sell input: {e}")

    def start_prediction(self):
        """
        Starts the prediction process in a new thread to keep the UI responsive.
        """
        thread = threading.Thread(target=self.run_prediction)
        thread.start()

    def run_prediction(self):
        """
        Gathers user input, validates it, runs prediction, displays the result,
        and saves the prediction to the database.
        """
        try:
            raw_inputs = {
                'open': self.entries['open'].get(),
                'market_cap': self.entries['market_cap'].get(),
                'buy': self.entries['buy'].get(),
                'sell': self.entries['sell'].get(),
                'sentiment': self.entries['sentiment'].get(),
                '7d_ma': self.entries['7d_ma'].get(),
                'rsi': self.entries['rsi'].get()
            }

            validated = self.controller.validate_inputs(raw_inputs)
            prediction = self.controller.predict(validated)

            self.show_result(prediction)
            self.controller.save_prediction(validated, prediction)

        except Exception as e:
            logging.error(f"Prediction error: {str(e)}")
            self.show_error(str(e))

    def show_result(self, prediction):
        """
        Displays the prediction result in the result label.

        Args:
            prediction (float): Predicted price of Bitcoin.
        """
        result_text = f"Predicted price: ${prediction:.2f}"
        self.result_label.config(text=result_text, fg=self.bitcoin_orange)

    def show_error(self, message):
        """
        Displays an error message in the result label and clears it after 4 seconds.

        Args:
            message (str): Error message to display.
        """
        self.result_label.config(text=message, fg="#CF6679")
        self.root.after(4000, lambda: self.result_label.config(text=""))
