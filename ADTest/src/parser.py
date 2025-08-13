import json
from pathlib import Path
from typing import Union, Dict

class RequestParser:

    def __init__(self, request_source: Union[Path, str], is_file: bool = True):
        self.request_source = request_source
        self.is_file = is_file

    def parse(self) -> Dict:
        if self.is_file:
            return self._parse_from_file(self.request_source)
        return self._parse_from_string(self.request_source)

    @staticmethod
    def _parse_from_file(file_path: Path) -> Dict:
        with open(file_path, encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _parse_from_string(json_string: str) -> Dict:
        return json.loads(json_string)