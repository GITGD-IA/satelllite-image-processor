import json


IMAGES_PROCESSED_PATH_FILE = './SENTINEL2/Praderas/_SYSTEM/images_processed.json'

def get_images_processed_path_file(VI_type):
    return f'./SENTINEL2/Praderas/_SYSTEM/images_processed/{VI_type}.json'

def load_images_processed(file):
    try:
        with open(file, 'r') as file:
            return set(json.load(file))
    except FileNotFoundError:
        return set()

def save_images_processed(image, file):
    images_processed = load_images_processed(file)
    images_processed.add(image)
    with open(file, 'w') as file:
        json.dump(list(images_processed), file)