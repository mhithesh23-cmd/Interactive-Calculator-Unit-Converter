# Interactive Calculator & Unit Converter

A beginner-friendly Python command-line project combining arithmetic, live currency conversion, and common unit conversions.

## Features

- Arithmetic: addition (+), subtraction (-), multiplication (*), division (/), modulus (%).
- Currency: converts common ISO currency codes using live reference rates from the [Frankfurter API](https://www.frankfurter.app/docs/).
- Units:
  - Length: m, km, cm, mm, mi, ft, in
  - Weight: kg, g, mg, lb, oz
  - Temperature: c, f, k
  - Time: s, min, hr, day
- Input validation and readable error messages.
- Repeating menu until the user chooses Exit.

## Requirements

- Python 3.9 or later
- Internet connection for live currency conversion

## Setup (Windows PowerShell)

Open this folder in VS Code, then run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, run `python -m pip install -r requirements.txt` and then `python main.py` without activating the environment.

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Currency conversion note

Currency conversion calls `https://api.frankfurter.app/latest`. It needs an internet connection. The returned reference rate may differ from rates charged by banks, card networks or money-transfer providers.

## Project structure

```text
Interactive_Calculator_Unit_Converter/
├── main.py
├── calculator.py
├── currency_converter.py
├── unit_converter.py
├── requirements.txt
├── assumptions.txt
├── README.md
└── tests/
    └── test_conversions.py
```

## Limitations

- The application runs in a terminal; it is not a graphical application.
- Currency conversion depends on the external API and network availability.
- The supported currencies and units are limited to those accepted by the API and listed in the program.

## License

For educational use. You may adapt the project for your coursework.
