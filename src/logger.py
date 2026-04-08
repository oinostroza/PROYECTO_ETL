import logging
import os
from datetime import datetime

class EtlLogger:
    def __init__(self, log_name="etl_process"):
        if not os.path.exists('logs'):
            os.makedirs('logs')
            
        log_file = f"logs/{log_name}_{datetime.now().strftime('%Y%m%d')}.log"
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()  
            ]
        )
        self.logger = logging.getLogger(log_name)

    def info(self, message):
        self.logger.info(message)

    def error(self, message):
        self.logger.error(message)

    def warning(self, message):
        self.logger.warning(message)
