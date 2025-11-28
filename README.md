
# Excel Data Validation & Quality Checker

This project provides a complete automated system for validating Excel files based on a flexible JSON schema.

## Features
- Required field validation
- Type checking (string, number)
- Pattern validation (Email, Date, Invoice No., etc.)
- Numeric range validation (min/max)
- Unique-key detection
- Detailed Excel report of all issues
- PDF summary report

## How It Works
1. Place your Excel file in the `input/` folder.
2. Define your rules in `src/schema.json`.
3. Run the pipeline:
   ```
   python src/main.py
   ```
4. Outputs generated:
   - `output/validation_report.xlsx`
   - `output/summary.pdf`

## Ideal For
- Companies validating incoming customer data
- HR departments checking employee spreadsheets
- Finance teams checking invoice formats
- Freelance automation tasks on Upwork/Fiverr

## Customization
You can extend:
- Column rules
- Patterns
- Value ranges
- Unique keys
