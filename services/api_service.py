import requests
from utils.logger import Logger
import os

BASE_URL = os.getenv('MONITOR_CANA_API_URL') or ' https://monitorcana.mexicantechsolutions.com/api/'

class MonitorCanaApiService:
    @staticmethod
    def upload_satellite_image(file_to_upload: str):

        if not os.path.isfile(file_to_upload):
            print(f"File not found: {file_to_upload}")
            exit(1)

        try:
            with open(file_to_upload, 'rb') as f:
                files = {'file': (file_to_upload, f, 'application/zip')}
                response = requests.post(
                    url=f"{BASE_URL}satellite-products/",
                    files=files
                )

                if response.status_code == 200:
                    print("File uploaded successfully.")
                    print(response.json())
                    return True
                else:
                    print(f"Failed to upload file. Status code: {response.status_code}")
                    print(f"Response: {response.text}")
                    return False
                
        except requests.exceptions.RequestException as e:
            print(f"An error occurred during file upload: {e}")
            return False
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return False
        
    @staticmethod
    def get_image_paths() -> list[str]:
        try:
            response = requests.get(f"{BASE_URL}satelite/imgs_stored_paths")
            if response.status_code == 200:
                paths = response.json()['paths']
                return paths
            else:
                return None
        except requests.exceptions.RequestException as e:
            print(f"Error connecting to the API: {e}")
            return None

    @staticmethod
    def get_satellite_dates():
        try:
            response = requests.get(f"{BASE_URL}satelite/dates")

            satellite_dates = response.json()
            return satellite_dates['dates']
        except Exception as e:
            return e
        
    @staticmethod
    def insert_satellite_data(records, table):
        try:
            payload = {"records": records}
            response = requests.post(
                f"{BASE_URL}satelite/{table}", 
                json=payload,
                headers={
                    "Content-Type": "application/json"
                    }
                )

            if response.status_code == 201:
                Logger.info("Data inserted successfully.")
                return response.json()
            if response.status_code != 201:
                response.raise_for_status()
                Logger.info(f"response: {response.text})")
        except requests.exceptions.HTTPError as e:
            Logger.error(f"An error occurred: {e}")
            return e
        
    @staticmethod
    def add_satellite_img_data(records, table):
        try:
            payload = {"records": records}
            response = requests.post(
                f"{BASE_URL}satelite/{table}", 
                json=payload,
                headers={
                    "Content-Type": "application/json"
                    }
                )

            if response.status_code == 201:
                Logger.info("Image data added successfully.")
                return response.json()
            if response.status_code != 201:
                response.raise_for_status()
                Logger.info(f"response: {response.text})")
        except requests.exceptions.HTTPError as e:
            Logger.error(f"An error occurred: {e}")
            return e