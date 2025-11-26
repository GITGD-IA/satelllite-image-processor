from services.api_service import MonitorCanaApiService
import os
from pathlib import Path

def get_stored_imgs():
    imgs_stored_paths = MonitorCanaApiService.get_image_paths()
    imgs_stored = []
    for path in imgs_stored_paths:
        imgs_stored.append(path.split('/')[-2])
    return imgs_stored

def get_local_imgs(ranch_path: Path) -> list[dict]:
    local_imgs = []
    for root, dirs, files in os.walk(ranch_path):
        for dirname in dirs:
            if dirname.endswith('.SAFE'):
                local_imgs.append({'path': os.path.join(root, dirname), 'file': dirname})
    return local_imgs

ranch_path = Path("./SENTINEL2/Praderas")
print(f"Ranch path: {ranch_path}")
imgs_stored = get_stored_imgs()
local_imgs = get_local_imgs(ranch_path)

def get_imgs_to_upload() -> list[dict]:
    imgs_to_upload = []
    for img in local_imgs:
        if img['file'] not in imgs_stored:
            imgs_to_upload.append(img)
    return imgs_to_upload
