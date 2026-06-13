# Kurdish Latinizer

A Python library for converting Kurdish text between the Latin and Arabic scripts.

## Features

- Latin → Arabic script conversion
- Arabic → Latin script conversion
- Supports all standard Kurdish Latin alphabet characters (ç, ê, î, ş, û, ü, ł, ř, ň …)

## Usage

```python
from src.converter import latin_to_arabic, arabic_to_latin

print(latin_to_arabic("ser"))   # سەر
print(arabic_to_latin("سەر"))  # ser
```

## Project Structure

```
kurdish-latinizer/
├── src/
│   ├── __init__.py
│   └── converter.py
└── tests/
    └── test_converter.py
```

## Running Tests

```bash
pip install pytest
pytest
```

## License

MIT
