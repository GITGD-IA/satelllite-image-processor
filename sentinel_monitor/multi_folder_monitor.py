import time 
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
import re

from data_processing.create_csv import insert_ts_csv
from data_processing.data_inserter import insert_iv_data
from utils.logger import Logger

ROOT_PROJECT = os.getenv('SIP_WORK_DIRECTORY') #Path('./SENTINEL2/Praderas').resolve().__str__()
RANCH_PATH = f'{ROOT_PROJECT}/SENTINEL2/Praderas'

class HandlerFolder(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory and event.src_path.endswith('.SAFE'):
            Logger.info(f"New directory created: {event.src_path}")
            time.sleep(2)
            insert_ts_csv()
            insert_iv_data()
        
def monitor_multiple_folders():
    base_directory = RANCH_PATH
    directories_to_monitor = filter_year_folders(base_directory)

    observer = Observer()
    handler = HandlerFolder()

    for directory in directories_to_monitor:
        full_path = os.path.join(base_directory, directory)

        if os.path.exists(full_path):
            observer.schedule(handler, path=full_path, recursive=True)
            Logger.info(f"Monitoreando: {full_path}")
        else:
            Logger.warning(f"ADVERTENCIA: La carpeta: {full_path} no existe")

    observer.start()
    Logger.info("Monitor de carpetas iniciado. Presiona Ctrl+C para detener.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        Logger.info("\nDeteniendo el monitor de carpetas...")
    
    observer.join()

def filter_year_folders(base_directory: str) -> list[str]:
    '''Filter and return folders that match year format (e.g., '2020', '1999').'''
    return [
        folder for folder in os.listdir(base_directory)
        if os.path.isdir(os.path.join(base_directory, folder)) and is_year(folder)
    ]

def is_year(folder_name: str) -> bool:
    pattern = r'^(19|20)\d{2}$'
    return bool(re.match(pattern, folder_name))




