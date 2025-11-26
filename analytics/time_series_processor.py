from analytics.time_series import timeSeries
from visuals.RGB_VI import rgbvis

from data_processing.df_validator import validate_dict

def process_satellite_indices(ranch_path: str, imgs_paths: list) -> list[dict]:
    indices_config = [
        {'name': 'NDVI', 'table': 'Satelite_NDVI'},
        {'name': 'GNDVI', 'table': 'Satelite_GNDVI'},
        {'name': 'NDWIGS', 'table': 'Satelite_NDWIG'},
        {'name': 'NDWINS', 'table': 'Satelite_NDWINS'}
    ]

    results = {config['name']: [] for config in indices_config}

    for img in imgs_paths:
        rgbvi = rgbvis(ranch_path, img, 10)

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

    return output
