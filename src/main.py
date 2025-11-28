
import pandas as pd
from validator import load_schema, validate_df
from report import pdf_report


df = pd.read_excel('input/sample.xlsx')
schema = load_schema('src/schema.json')

issues = validate_df(df, schema)

issues.to_excel('output/validation_report.xlsx', index=False)

stats = {
    'rows': len(df),
    'issues': len(issues)
}

pdf_report('output/summary.pdf', stats, issues)

print('Validation complete.')
