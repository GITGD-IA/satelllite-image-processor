import json, os
from utils.logger import Logger

ROOT = os.getenv('SIP_WORK_DIRECTORY')

def get_images_processed_path_file(VI_type):
    VI_json_file = f'{ROOT}/SENTINEL2/Praderas/_SYSTEM/images_processed/{VI_type}.json'
    if not os.path.exists(os.path.dirname(VI_json_file)):
        try:
            with open(VI_json_file, 'w') as file:
                pass
            Logger.info(f"Created file {VI_json_file}")
        except Exception as e:
            Logger.error(e)
    return VI_json_file

def load_images_processed(file):
    try:
        with open(file, 'r') as file:
            return set(json.load(file))
    except FileNotFoundError:
        return set()

def save_images_processed(image, file):
    images_processed = load_images_processed(file)
    images_processed.add(image)
    try:
        with open(file, 'w') as file:
            json.dump(list(images_processed), file)
    except Exception as e:
        print(f"Error saving processed images: {e}")
