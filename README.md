# csvstats

A small command-line tool that prints statistics of a CSV file.

## Usage

```
python csvstats.py sales.csv
```

## Example output

```
File: sales.csv
Rows: 7
Columns: date, product, quantity, price
Empty values: date=0, product=0, quantity=0, price=0
quantity: min=1.0 max=10.0 avg=4.29
price: min=25.0 max=1500.0 avg=510.00
```

## What it shows

- number of rows
- column names
- empty values per column
- min / max / average of numeric columns

---

# Shop inventory

A small Python library to manage shop items, saved as JSON.

## Project structure

- shop/models.py: the Item class (with validation)
- shop/store.py: the Inventory class, save and load
- shop/errors.py: custom errors
- tests/: pytest tests
- main.py: example program

## Run

```
pip install -r requirements.txt
python main.py
```

## Test

```
pytest
```

## Settings (.env)

- APP_NAME: name shown in the log
- LOG_LEVEL: DEBUG, INFO, WARNING or ERROR
- DATA_FILE: where the inventory is saved