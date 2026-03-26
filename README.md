# JSON Validator

一个简单的 JSON 格式检查工具。

## 功能

- 检查 JSON 文件格式是否正确
- 验证 JSON 字符串
- 支持命令行操作

## 安装

```bash
pip install -r requirements.txt
```

## 使用方法

```bash
# 检查 JSON 文件
python json_validator.py file example.json

# 检查 JSON 字符串
python json_validator.py string '{"name": "test", "value": 123}'
```