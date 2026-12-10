"""Tkinter GUI for the calculator app."""

import tkinter as tk

from .core import CalculatorError, evaluate, format_result

BUTTON_LAYOUT = [
    ("C", "⌫", "%", "/"),
    ("7", "8", "9", "*"),
    ("4", "5", "6", "-"),
    ("1", "2", "3", "+"),
    ("±", "0", ".", "="),
]

FONT = ("Helvetica", 18)
DISPLAY_FONT = ("Helvetica", 28)


class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.expression = ""
        self._build_display()
        self._build_buttons()
        self._bind_keys()

    def _build_display(self):
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            self,
            textvariable=self.display_var,
            font=DISPLAY_FONT,
            justify="right",
            state="readonly",
            readonlybackground="white",
            bd=8,
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=8)

    def _build_buttons(self):
        for row_index, row in enumerate(BUTTON_LAYOUT, start=1):
            for col_index, label in enumerate(row):
                button = tk.Button(
                    self,
                    text=label,
                    font=FONT,
                    width=4,
                    command=lambda value=label: self.on_button(value),
                )
                button.grid(row=row_index, column=col_index, sticky="nsew", padx=2, pady=2)

    def _bind_keys(self):
        self.bind("<Key>", self._on_key)
        self.bind("<Return>", lambda event: self.on_button("="))
        self.bind("<BackSpace>", lambda event: self.on_button("⌫"))
        self.bind("<Escape>", lambda event: self.on_button("C"))

    def _on_key(self, event):
        if event.char and event.char in "0123456789+-*/.%()":
            self.on_button(event.char)

    def on_button(self, value: str):
        if value == "C":
            self.expression = ""
        elif value == "⌫":
            self.expression = self.expression[:-1]
        elif value == "=":
            self._calculate()
        elif value == "±":
            self._negate()
        else:
            self.expression += value
        self.display_var.set(self.expression or "0")

    def _calculate(self):
        if not self.expression:
            return
        try:
            result = evaluate(self.expression)
        except CalculatorError as exc:
            self.display_var.set(str(exc))
            self.expression = ""
            return
        self.expression = format_result(result)

    def _negate(self):
        if self.expression.startswith("-"):
            self.expression = self.expression[1:]
        elif self.expression:
            self.expression = "-" + self.expression


def main():
    app = CalculatorApp()
    app.mainloop()


if __name__ == "__main__":
    main()
