import logging

class Logger:
    @staticmethod
    def info(message):
        logging.info(message)
    def debug(message):
        logging.debug(message)
    def warning(message):
        logging.warning(message)
    def error(message):
        logging.error(message)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')