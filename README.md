# Python Data Cleaning and Report Tool

A beginner-friendly Python mini project that cleans student marks from a CSV file and generates a summary report.

## Features
- Removes extra spaces and standardizes name capitalization.
- Skips missing names, invalid marks and marks outside 0–100.
- Removes duplicate records with the same normalized name and marks.
- Exports cleaned data and calculates average, highest and lowest marks.

## Run
Requires Python 3. No external packages are needed.

```bash
python main.py
```

Edit `students.csv` to use your own data. It must have `name` and `marks` columns.

## Output
The program creates `cleaned.csv` and `report.txt` in the project folder and prints the report.

```text
Valid records: 5
Skipped records: 4
Average marks: 85.00
Highest marks: 95.00
Lowest marks: 75.00
```
