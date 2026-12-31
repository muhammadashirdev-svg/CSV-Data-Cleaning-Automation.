# CSV Data Cleaning Automation 🧹

A Python automation tool that cleans CSV files automatically and prepares data for further analysis.

## Features

- Automatically reads CSV files from an input folder.
- Removes rows containing missing values.
- Removes duplicate records.
- Standardizes names and city names.
- Removes unnecessary spaces from text.
- Processes multiple CSV files automatically.
- Saves cleaned files in an output folder.
- Reports how many rows were removed.

## Technologies Used

- Python
- Pandas
- pathlib

## How to Run

1. Install the required library:

```bash
pip install pandas
```

2. Place your CSV files inside the `input` folder.
3. Run the program:

```bash
python main.py
```

4. Find the cleaned CSV files inside the `output` folder.

## Purpose

This project demonstrates how Python can automate repetitive data-cleaning tasks and prepare datasets for analysis.
