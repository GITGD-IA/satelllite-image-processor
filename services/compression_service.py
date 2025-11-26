import zipfile
import os
from pathlib import Path

class CompressionService:
    @staticmethod
    def compress_directory_to_zip(directory_path: Path, destination: str) -> None:
        directory_path = directory_path.resolve()
        directory_zip_name = directory_path.with_suffix('.zip')
        with zipfile.ZipFile(str(destination / directory_zip_name.name), 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(directory_path):
                for file in files:
                    file_path = Path(root) / file
                    arcname = file_path.relative_to(directory_path.parent)
                    zipf.write(file_path, arcname)
    
    @staticmethod
    def compress_folders(ranch_path: Path, destination: Path = None):
        ranch_path = Path(ranch_path)
        print(f"Ranch path: {ranch_path.resolve()}")
        years_to_process = [d for d in ranch_path.iterdir() if d.is_dir()]

        print(f"Years to process: {[y.name for y in years_to_process]}")
        for year_path in years_to_process:
            print(f"Current year path: {str(year_path)}")
            print(f"Processing year path: {year_path.resolve()}")
            if not year_path.exists():
                continue
            
            print(f"\n--- Processing year: {year_path.name} ---")

            safe_directories = [d for d in year_path.iterdir() 
                               if d.is_dir() and d.name.endswith('.SAFE')]

            for safe_dir in safe_directories:
                zip_filename = safe_dir.with_suffix('.zip')
                print(f"Compressing {safe_dir.name} to {zip_filename.name}...")

                if destination.exists() and destination.is_dir():
                    with zipfile.ZipFile(str(destination / zip_filename.name), 'w', zipfile.ZIP_DEFLATED) as zipf:
                        for root, dirs, files in os.walk(safe_dir):
                            for file in files:
                                file_path = Path(root) / file
                                arcname = file_path.relative_to(safe_dir.parent)
                                zipf.write(file_path, arcname)