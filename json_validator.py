#!/usr/bin/env python3
"""Validate a UTF-8 file or JSON string, without loading a schema."""
import argparse
import json
from pathlib import Path


def reject_constant(value):
    raise ValueError(f'{value} is not a JSON number')


def validate_json_string(json_str):
    try:
        json.loads(json_str, parse_constant=reject_constant, parse_int=str, parse_float=str)
    except (ValueError, RecursionError) as error:
        return False, f'Invalid JSON: {error}'
    return True, 'Valid JSON'


def validate_json_file(file_path):
    try:
        text = Path(file_path).read_text(encoding='utf-8')
    except FileNotFoundError:
        return False, f'File not found: {file_path}'
    except (OSError, UnicodeError) as error:
        return False, f'Cannot read file: {error}'
    return validate_json_string(text)


def main():
    parser = argparse.ArgumentParser(description='检查 JSON 语法')
    parser.add_argument('type', choices=['file', 'string'])
    parser.add_argument('content', help='文件路径或 JSON 字符串')
    args = parser.parse_args()
    validate = validate_json_file if args.type == 'file' else validate_json_string
    valid, message = validate(args.content)
    print(message)
    return 0 if valid else 1


if __name__ == '__main__':
    raise SystemExit(main())
