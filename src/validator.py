
import pandas as pd
import re
import json


def load_schema(path):
    with open(path, 'r') as f:
        return json.load(f)


def validate_column_type(series, expected_type):
    if expected_type == 'number':
        return series.apply(lambda x: isinstance(x, (int, float)))
    elif expected_type == 'string':
        return series.apply(lambda x: isinstance(x, str))
    return pd.Series([True] * len(series))


def validate_pattern(series, pattern):
    regex = re.compile(pattern)
    return series.apply(lambda x: bool(regex.match(str(x))) if isinstance(x, str) else False)


def validate_df(df, schema):
    results = []

    for col, rules in schema['columns'].items():
        if col not in df.columns:
            results.append([col, 'missing_column', 'Column not found'])
            continue

        s = df[col]

        if rules.get('required', False):
            missing = s.isna() | (s == '')
            for idx in s[missing].index:
                results.append([col, 'missing_value', int(idx)])

        if 'type' in rules:
            type_ok = validate_column_type(s, rules['type'])
            for idx in (~type_ok).index:
                if not type_ok[idx]:
                    results.append([col, 'wrong_type', int(idx)])

        if 'pattern' in rules:
            pattern_ok = validate_pattern(s, rules['pattern'])
            for idx in (~pattern_ok).index:
                if not pattern_ok[idx]:
                    results.append([col, 'pattern_mismatch', int(idx)])

        if 'min' in rules or 'max' in rules:
            if pd.api.types.is_numeric_dtype(s):
                if 'min' in rules:
                    for idx in s[s < rules['min']].index:
                        results.append([col, 'value_below_min', int(idx)])
                if 'max' in rules:
                    for idx in s[s > rules['max']].index:
                        results.append([col, 'value_above_max', int(idx)])

    for key in schema.get('unique_keys', []):
        duplicates = df[df[key].duplicated()].index
        for idx in duplicates:
            results.append([key, 'duplicate_key', int(idx)])

    return pd.DataFrame(results, columns=['column', 'issue', 'row'])
