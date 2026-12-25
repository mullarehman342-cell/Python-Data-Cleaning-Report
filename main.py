import csv
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent


def clean_data(input_path):
    cleaned = []
    seen = set()
    skipped = 0
    with input_path.open(newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not {'name', 'marks'}.issubset(reader.fieldnames):
            raise ValueError('CSV must contain name and marks columns.')
        for row in reader:
            name = (row.get('name') or '').strip().title()
            raw_marks = (row.get('marks') or '').strip()
            try:
                marks = float(raw_marks)
            except ValueError:
                skipped += 1
                continue
            if not name or not 0 <= marks <= 100:
                skipped += 1
                continue
            key = (name.casefold(), marks)
            if key in seen:
                skipped += 1
                continue
            seen.add(key)
            cleaned.append({'name': name, 'marks': marks})
    return cleaned, skipped


def main():
    rows, skipped = clean_data(BASE / 'students.csv')
    with (BASE / 'cleaned.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['name', 'marks'])
        writer.writeheader()
        writer.writerows(rows)
    report = [f'Valid records: {len(rows)}', f'Skipped records: {skipped}']
    if rows:
        marks = [row['marks'] for row in rows]
        report.extend([f'Average marks: {mean(marks):.2f}',
                       f'Highest marks: {max(marks):.2f}',
                       f'Lowest marks: {min(marks):.2f}'])
    else:
        report.append('No valid records to calculate statistics.')
    output = '\n'.join(report)
    (BASE / 'report.txt').write_text(output + '\n', encoding='utf-8')
    print(output)


if __name__ == '__main__':
    main()
