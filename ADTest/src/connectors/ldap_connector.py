from typing import List, Dict
from .iad_connector import IADConnector

class LDAPConnector(IADConnector):
    def __init__(self, server_uri: str, username: str, password: str):
        self.server_uri = server_uri
        self.username = username
        self.password = password

    def search(self, ldap_filter: str) -> List[Dict]:
        raise NotImplementedError("LDAP search not implemented yet")

    def lock_user_account(self, user_id: str, reason: str, timestamp: str):
        raise NotImplementedError("LDAP lock not implemented yet")

    def update_user_description(self, user_id: str, new_description: str):
        raise NotImplementedError("LDAP update not implemented yet")
    