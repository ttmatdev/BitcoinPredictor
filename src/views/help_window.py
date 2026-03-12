import tkinter as tk
from tkinter import ttk

class HelpWindow:
    """
    A window that provides explanations for each input field required by the application.
    This window is shown as a pop-up using Tkinter's Toplevel.
    """

    def __init__(self, parent):
        """
        Initializes the HelpWindow with detailed information about each input field.

        Args:
            parent (tk.Widget): The parent window to which this Toplevel window is attached.
        """
        self.window = tk.Toplevel(parent)
        self.window.title("Help – Input Explanation")
        self.window.geometry("750x700")

        bg_dark = "#121212"
        bg_card = "#1E1E1E"
        text_primary = "#FFFFFF"
        text_secondary = "#B0B0B0"
        bitcoin_orange = "#F7931A"

        self.window.configure(bg=bg_dark)

        # Main scrollable-like structure, we'll just pack the cards center
        main_container = tk.Frame(self.window, bg=bg_dark)
        main_container.pack(fill="both", expand=True, padx=40, pady=40)

        title_label = tk.Label(
            main_container,
            text="How to interpret inputs",
            font=("Segoe UI", 24, "bold"),
            fg=text_primary,
            bg=bg_dark
        )
        title_label.pack(anchor="w", pady=(0, 20))

        help_items = [
            ("Opening price (USD)", "The exact price of Bitcoin at the start of the trading day.\nIf you are predicting for tomorrow, enter today's closing price or current price."),
            ("Market cap", "The total fiat value of all mined Bitcoins (Price × Circulating Supply)."),
            ("Buy sentiment (0–100)", "Google trends metric representing search volume for 'Buy Bitcoin' or similar positive searches. Valued from 0 (no interest) to 100."),
            ("Sell sentiment (0–100)", "Google trends metric representing search volume for pessimistic sell searches."),
            ("Sentiment (Buy - Sell)", "The net difference between Buy format and Sell format. Use the \"MATCH\" button to auto-calculate."),
            ("7-Day Moving Avg", "The average of Bitcoin's closing price over the past 7 days. Smooths out volatility."),
            ("RSI (0–100)", "Relative Strength Index. A momentum indicator. Typically, RSI > 70 implies overbought, RSI < 30 implies oversold.")
        ]

        # Inner card wrapper
        card_frame = tk.Frame(main_container, bg=bg_card, bd=0, padx=25, pady=25)
        card_frame.pack(fill="both", expand=True)

        for i, (title, desc) in enumerate(help_items):
            lbl_title = tk.Label(
                card_frame,
                text=title,
                font=("Segoe UI", 14, "bold"),
                fg=bitcoin_orange,
                bg=bg_card,
                anchor="e",
                justify="right"
            )
            lbl_title.grid(row=i, column=0, sticky="ne", padx=(0, 15), pady=(10, 10))

            lbl_desc = tk.Label(
                card_frame,
                text=desc,
                font=("Segoe UI", 12),
                fg=text_secondary,
                bg=bg_card,
                justify="left",
                wraplength=450
            )
            lbl_desc.grid(row=i, column=1, sticky="nw", pady=(12, 10))

        # Adjust column weights
        card_frame.grid_columnconfigure(0, weight=1, minsize=200)
        card_frame.grid_columnconfigure(1, weight=3)
