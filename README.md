# JSON 语法检查

只用 Python 3 标准库。传入 UTF-8 文件或一段 JSON，合法返回 `0`，语法错误或读文件失败返回 `1`，命令行用法错误返回 `2`。

```sh
python3 json_validator.py string '{"enabled": true}'
python3 json_validator.py file config.json
```

例如 `{"count":}` 会报告 `Expecting value: line 1 column 10 (char 9)`。`NaN` 和正负 `Infinity` 不是 JSON 数字，都会被拒绝。工具不校验字段含义、重复键或 JSON Schema。

运行测试：`python3 -m unittest`。
