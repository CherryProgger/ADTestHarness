from pathlib import Path
from connectors.json_connector import JSONConnector
from parser import RequestParser
from processor import RequestProcessor
import logging

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[logging.StreamHandler()]
    )

    BASE_DIR = Path(__file__).parent.parent
    directory_file = BASE_DIR / "data" / "directory.json"
    request_file = BASE_DIR / "data" / "requests" / "REQ_1.json" 

    ad = JSONConnector(directory_file)
    parser = RequestParser(request_file)
    processor = RequestProcessor(ad)

    for request_data in parser.parse():
        logging.info(f"=== Обработка заявки {request_data.get('RequestId')} ===")
        result = processor.process(request_data)
        print(f"{request_data.get('RequestId')}: {result}")