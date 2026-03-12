import tkinter as tk
import webbrowser

class links_window:
    """
    A GUI window that displays a list of helpful external links related to Bitcoin data.
    Each link is clickable and opens in the default web browser.
    """

    def __init__(self, master):
        """
        Initializes the links window as a Toplevel window.

        Args:
            master (tk.Widget): The parent Tkinter widget.
        """
        self.window = tk.Toplevel(master)
        self.window.title("Helpful Links")
        self.window.geometry("850x700")

        bg_dark = "#121212"
        bg_card = "#1E1E1E"
        bg_hover = "#2B2B2B"
        text_primary = "#FFFFFF"
        text_secondary = "#B0B0B0"
        bitcoin_orange = "#F7931A"
        bitcoin_hover = "#E88512"

        self.window.configure(bg=bg_dark)

        title_label = tk.Label(
            self.window,
            text="Helpful Links to Gather Data",
            font=("Segoe UI", 24, "bold"),
            fg=text_primary,
            bg=bg_dark
        )
        title_label.pack(pady=(30, 10))

        content_frame = tk.Frame(self.window, bg=bg_dark)
        content_frame.pack(fill="both", expand=True, padx=40, pady=10)

        links = [
            {
                "url": "https://finance.yahoo.com/quote/BTC-USD/history/",
                "title": "Yahoo Finance – Open",
                "description": "Search for the open value from today and paste it into the predictor."
            },
            {
                "url": "https://finance.yahoo.com/quote/BTC-USD/history/",
                "title": "Yahoo Finance – 7MA",
                "description": "Search for the closing values of the last 7 days and use the 7MA calculator to get the moving average."
            },
            {
                "url": "https://www.coingecko.com/en/coins/bitcoin",
                "title": "Market Cap",
                "description": "Search for the market capitalization value located in the Bitcoin statistics section."
            },
            {
                "url": "https://trends.google.com/trends/",
                "title": "Google Trends – Buy and Sell Sentiment",
                "description": "Type 'Sell bitcoin' or 'Buy bitcoin' into search. Filter Country to 'Worldwide' and Time to 'Last 7 days'."
            },
            {
                "url": "https://www.cryptowaves.app/relative-strength-index/BTC",
                "title": "Crypto Waves – RSI",
                "description": "Review the purple graph directly under the first chart. Take the RSI value for today from the purple box."
            },
        ]

        def on_enter(e, widget):
            widget.config(fg=bitcoin_hover)

        def on_leave(e, widget):
            widget.config(fg=bitcoin_orange)

        for link in links:
            card = tk.Frame(content_frame, bg=bg_card, padx=20, pady=15, bd=0)
            card.pack(fill="x", pady=8)

            txt_frame = tk.Frame(card, bg=bg_card)
            txt_frame.pack(side="left", fill="both", expand=True)

            link_name = tk.Label(
                txt_frame,
                text=link["title"],
                font=("Segoe UI", 16, "bold"),
                fg=bitcoin_orange,
                bg=bg_card,
                cursor="hand2"
            )
            link_name.pack(anchor="w")
            
            # Sub-link text
            link_url = tk.Label(
                txt_frame,
                text=link["url"],
                font=("Segoe UI", 10),
                fg=text_secondary,
                bg=bg_card,
                cursor="hand2"
            )
            link_url.pack(anchor="w", pady=(2, 8))

            description_label = tk.Label(
                txt_frame,
                text=link["description"],
                font=("Segoe UI", 13),
                fg=text_primary,
                bg=bg_card,
                wraplength=700,
                justify="left"
            )
            description_label.pack(anchor="w")

            # Bindings for both labels to act as buttons and support hover effects.
            for widget in (link_name, link_url):
                widget.bind("<Button-1>", lambda e, url=link["url"]: webbrowser.open(url))
                widget.bind("<Enter>", lambda e, w=widget: on_enter(e, w))
                widget.bind("<Leave>", lambda e, w=widget: on_leave(e, w))
