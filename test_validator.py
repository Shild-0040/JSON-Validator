import tempfile
import unittest
from pathlib import Path

from json_validator import validate_json_file, validate_json_string


class ValidatorTests(unittest.TestCase):
    def test_valid(self):
        for value in ['null', 'true', '"NaN"', '[1.2e-5]', '{"名称":"苹果"}', '1' * 5000]:
            self.assertTrue(validate_json_string(value)[0])

    def test_invalid(self):
        for value in ['NaN', '[Infinity]', '-Infinity', '{"x":}', '[true,]', '01', '']:
            self.assertFalse(validate_json_string(value)[0])
        self.assertIn('line 1 column 10', validate_json_string('{"count":}')[1])

    def test_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'input.json'
            self.assertFalse(validate_json_file(path)[0])
            for content, valid in [(b'{}', True), (b'NaN', False), (b'\xff', False)]:
                path.write_bytes(content)
                self.assertEqual(validate_json_file(path)[0], valid)
