import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

import sys
import os
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from create_csv import insert_ts_csv
from database.data_inserter import insert_iv_data

class FileHandler(FileSystemEventHandler):
    def __init__(self, watch_directory):
        self.watch_directory = watch_directory

    def on_created(self, event):
        if not event.is_directory:
            print(f"File created: {event.src_path}")
        if event.is_directory and event.src_path.endswith('.SAFE'):
            print(f"Directory created: {event.src_path}")
            insert_ts_csv()
            insert_iv_data()

def monitor_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

    event_handler = FileHandler(directory)
    observer = Observer()
    observer.schedule(event_handler, directory, recursive=False)
    
    observer.start()
    print(f"Monitoring directory: {directory}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        
    observer.join()

if __name__ == "__main__":
    monitor_directory('/home/emaahm08/residencia/satellite_image_processor/SENTINEL2/Praderas/2024')
