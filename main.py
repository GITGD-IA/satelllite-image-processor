#from sentinel_monitor.multi_folder_monitor import monitor_multiple_folders
from analytics.time_series import timeSeries
from data_processing.df_validator import validate_dict
from data_processing.upload_imgs_filter import get_imgs_to_upload
from analytics.time_series_processor import process_satellite_indices

from visuals.RGB_VI import rgbvis

from services.compression_service import CompressionService
from services.api_service import MonitorCanaApiService

from pathlib import Path
import time
from rich.console import Console

if __name__ == "__main__":
    #monitor_multiple_folders()
    destination = Path("./SENTINEL2/compressed_files")
    ranch_path = './SENTINEL2/Praderas/'

    console = Console()
    console.print("\n[bold]Obteniendo imágenes nuevas para subir...[/bold]\n")
    
    with console.status("[yellow]Procesando...[/yellow]", spinner="line"):
        imgs_to_upload = get_imgs_to_upload()
        time.sleep(2)
    console.print(f"[green]Se encontraron {len(imgs_to_upload)} imágenes para subir.[/green]\n")

    #print(f"Imagenes para subir: {imgs_to_upload}\n")
    #time.sleep(2)
    indices_config = [
                {'name': 'NDVI', 'table': 'Satelite_NDVI'},
                {'name': 'GNDVI', 'table': 'Satelite_GNDVI'},
                {'name': 'NDWIGS', 'table': 'Satelite_NDWIG'},
                {'name': 'NDWINS', 'table': 'Satelite_NDWINS'}
            ]
        
    results = {config['name']: [] for config in indices_config}
    
    for img in imgs_to_upload:
        print(f"Comprimiendo imagen: {img['path']} ...")
        
        CompressionService.compress_directory_to_zip(Path(img['path']), destination)

        print(f"Subiendo imagen: {img['path']} ...")

        file_to_upload = str(destination / Path(img['path']).with_suffix('.zip').name)
        if MonitorCanaApiService.upload_satellite_image(file_to_upload):
            
            rgbvi = rgbvis(ranch_path, f"{img['path']}/", 10)

            for config in indices_config:
                ts = timeSeries(ranch_path, config['name'])
                values = validate_dict(
                    ts.getVIvalues(rgbvi), 
                    f"Satelite_{config['name']}"
                    )
                results[config['name']].append(values)

    output = [
        {'table': config['table'], 'records': results[config['name']]}
        for config in indices_config
    ]
    
    try:
        for iv_record in output:
            MonitorCanaApiService.insert_satellite_data(iv_record['records'], iv_record['table'])
    except Exception as e:
        print(f"Ocurrió un error al insertar los datos: {e}")
    print("Proceso completado.")
    