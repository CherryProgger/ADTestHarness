import json
import re
from pathlib import Path
from typing import List, Dict
from .iad_connector import IADConnector
import logging

logger = logging.getLogger(__name__)


class JSONConnector(IADConnector):
    """
    Коннектор, работающий с локальным JSON-файлом, имитирующим каталог пользователей.
    """

    def __init__(self, directory_file: Path):
        self.directory_file = directory_file
        self.directory = self._load()

    def _load(self) -> Dict:
        with open(self.directory_file, encoding="utf-8") as f:
            return json.load(f)

    def _save(self):
        with open(self.directory_file, "w", encoding="utf-8") as f:
            json.dump(self.directory, f, ensure_ascii=False, indent=4)

    def _iterate_users(self):
        for dc, ous in self.directory.items():
            for ou_name, entries in ous.items():
                for user in entries:
                    yield user, dc, ou_name

    def search(self, ldap_filter: str) -> List[Dict]:
        def match(user, attr, value):
            return str(user.get(attr)) == value

        simple_match = re.match(r"\((\w+)=([\w@._-]+)\)", ldap_filter)
        if simple_match:
            attr, value = simple_match.groups()
            return [u for u, _, _ in self._iterate_users() if match(u, attr, value)]

        and_match = re.match(
            r"\(&\((\w+)=([\w@._-]+)\)\((\w+)=([\w@._-]+)\)\)",
            ldap_filter
        )
        if and_match:
            attr1, val1, attr2, val2 = and_match.groups()
            return [
                u for u, _, _ in self._iterate_users()
                if match(u, attr1, val1) and match(u, attr2, val2)
            ]

        raise ValueError(f"Неподдерживаемый фильтр: {ldap_filter}")

    def lock_user_account(self, user_id: str, reason: str, timestamp: str):
        for user, _, _ in self._iterate_users():
            if user["id"] == user_id:
                user["locked"] = True
                logger.info("[LOCK] %s | Reason: %s | Time: %s", user['login'], reason, timestamp)
                break
        self._save()

    def update_user_description(self, user_id: str, new_description: str):
        for user, _, _ in self._iterate_users():
            if user["id"] == user_id:
                if "description" in user and user["description"] is not None:
                    logger.info("[INFO] Remove old description: %s", user['description'])
                    del user["description"]

                user["description"] = new_description
                logger.info("[SAVE] %s | New description: %s", user['login'], new_description)
                break
        self._save()