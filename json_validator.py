#!/usr/bin/env python3
"""
JSON Validator - 检查 JSON 格式是否正确
"""

import json
import sys
import argparse


def validate_json_string(json_str):
    """验证 JSON 字符串格式"""
    try:
        json.loads(json_str)
        return True, "Valid JSON"
    except json.JSONDecodeError as e:
        return False, f"Invalid JSON: {e}"


def validate_json_file(file_path):
    """验证 JSON 文件格式"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            json.load(f)
        return True, "Valid JSON"
    except FileNotFoundError:
        return False, f"File not found: {file_path}"
    except json.JSONDecodeError as e:
        return False, f"Invalid JSON: {e}"
    except Exception as e:
        return False, f"Error: {e}"


def main():
    parser = argparse.ArgumentParser(description='JSON 格式验证工具')
    parser.add_argument('type', choices=['file', 'string'], help='验证类型: file 或 string')
    parser.add_argument('content', help='文件路径或 JSON 字符串')

    args = parser.parse_args()

    if args.type == 'file':
        success, message = validate_json_file(args.content)
    else:
        success, message = validate_json_string(args.content)

    print(message)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()