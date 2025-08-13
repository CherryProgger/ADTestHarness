from typing import List, Dict

class IADConnector:

    def search(self, ldap_filter: str) -> List[Dict]:
        raise NotImplementedError

    def lock_user_account(self, user_id: str, reason: str, timestamp: str):
        raise NotImplementedError

    def update_user_description(self, user_id: str, new_description: str):
        raise NotImplementedError
    