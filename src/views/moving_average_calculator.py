import tkinter as tk
from tkinter import ttk

class MovingAverageCalculator:
    """
    A GUI window that allows users to input 7 closing prices and calculates the
    7-Day Moving Average (7MA). Designed as a Tkinter Toplevel window.
    """

    def __init__(self, parent):
        """
        Initializes the calculator window.

        Args:
            parent (tk.Widget): The parent window for this Toplevel window.
        """
        self.parent = parent
        self.create_window()

    def create_window(self):
        """
        Creates and configures the calculator GUI window,
        including all input fields, labels, and buttons.
        """
        self.window = tk.Toplevel(self.parent)
        self.window.title("7-Day Moving Average Calculator (7MA)")
        self.window.geometry("400x650")
        
        # Deep dark theme colors
        bg_dark = "#121212"
        bg_card = "#1E1E1E"
        text_primary = "#FFFFFF"
        text_secondary = "#B0B0B0"
        bitcoin_orange = "#F7931A"
        
        self.window.configure(bg=bg_dark)

        self.window.grid_rowconfigure(0, weight=1)
        self.window.grid_columnconfigure(0, weight=1)

        # The card wrapping the form
        container = tk.Frame(self.window, bg=bg_card, padx=30, pady=30, bd=0)
        container.place(relx=0.5, rely=0.5, anchor="center")

        title_label = tk.Label(
            container,
            text="Calculate 7MA",
            font=("Segoe UI", 20, "bold"),
            fg=text_primary,
            bg=bg_card
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 5))

        instruction_label = tk.Label(
            container,
            text="Enter 7 continuous closing prices:",
            font=("Segoe UI", 12),
            fg=text_secondary,
            bg=bg_card
        )
        instruction_label.grid(row=1, column=0, columnspan=2, pady=(0, 25))

        self.entries = []
        for i in range(7):
            entry = ttk.Entry(container, font=("Segoe UI", 14), width=28)
            entry.grid(row=i+2, column=0, columnspan=2, pady=6)
            self.entries.append(entry)

        self.result_label = tk.Label(
            container,
            text="",
            font=("Segoe UI", 16, "bold"),
            fg=bitcoin_orange,
            bg=bg_card,
            wraplength=300
        )
        self.result_label.grid(row=9, column=0, columnspan=2, pady=(25, 15))

        calculate_button = ttk.Button(
            container,
            text="CALCULATE",
            style="Predict.TButton",
            command=self.calculate_7ma
        )
        calculate_button.grid(row=10, column=0, columnspan=2, pady=(10, 0))

    def calculate_7ma(self):
        """
        Validates the input fields, checks for numerical and non-negative values,
        and calculates the average of the 7 inputs if valid.
        Displays an error message otherwise.
        """
        values = []
        for i, entry in enumerate(self.entries):
            val_raw = entry.get().strip().replace(" ", "").replace(",", ".")
            if not val_raw:
                self.result_label.config(text=f"Field #{i + 1} is empty.", fg="#CF6679")
                return
            try:
                number = float(val_raw)
                if number < 0:
                    self.result_label.config(text=f"Value in field #{i + 1} must not be negative.", fg="#CF6679")
                    return
                values.append(number)
            except ValueError:
                self.result_label.config(text=f"Field #{i + 1} is not a number.", fg="#CF6679")
                return

        if len(values) != 7:
            self.result_label.config(text="You must enter all 7 values.", fg="#CF6679")
            return

        average = sum(values) / 7
        self.result_label.config(text=f"Result: {average:.2f}", fg="#03DAC6")
