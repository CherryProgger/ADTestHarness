from datetime import datetime
from typing import Dict
import logging

logger = logging.getLogger(__name__)

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S" 
DESCRIPTION_DATE_FORMAT = "%d.%m.%y"
BLOCK_REASON = "Заблокирован заявкой"

class RequestProcessor:

    def __init__(self, ad_connector):
        self.ad = ad_connector

    def process(self, request_data: Dict) -> str:
        timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)

        for acc in request_data["Accounts"]:
            user_info_list = self.ad.search(f"(id={acc['Id']})")
            if user_info_list and user_info_list[0].get("locked"):
                logger.info("[SKIP] %s уже заблокирован", acc['Name'])
                continue

            self.ad.lock_user_account(acc["Id"], BLOCK_REASON, timestamp)

        date_str = datetime.now().strftime(DESCRIPTION_DATE_FORMAT)
        new_description = f"Заблокирован IDM, {date_str}, {request_data['RequestId']}"

        self.ad.update_user_description(request_data["Subject"]["Id"], new_description)

        return "done"