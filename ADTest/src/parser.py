import json
from pathlib import Path
from typing import Union, Dict, Any, List

class RequestParser:
    def __init__(self, request_source: Union[Path, str], is_file: bool = True):
        self.request_source = request_source
        self.is_file = is_file

    def parse(self) -> List[Dict[str, Any]]:
        if self.is_file:
            data = self._parse_from_file(self.request_source)
        else:
            data = self._parse_from_string(self.request_source)

        if isinstance(data, dict):
            data = [data]
        elif not isinstance(data, list):
            raise ValueError("Некорректный формат запроса: ожидается dict или list")

        for item in data:
            accounts_raw = item.get("Accounts")
            if isinstance(accounts_raw, str):
                try:
                    item["Accounts"] = json.loads(accounts_raw)
                except json.JSONDecodeError as e:
                    raise ValueError(f"Ошибка парсинга Accounts JSON-строки: {e}")
            elif not isinstance(accounts_raw, list):
                raise ValueError(f"Некорректный формат Accounts: {type(accounts_raw)}")

        return data

    @staticmethod
    def _parse_from_file(file_path: Path) -> Any:
        with open(file_path, encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _parse_from_string(json_string: str) -> Any:
        return json.loads(json_string)