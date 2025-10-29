from analytics.time_series import timeSeries
import os
from utils.logger import Logger

ROOT_PATH = os.getenv('SIP_WORK_DIRECTORY')
RANCH_PATH = f'{ROOT_PATH}/SENTINEL2/Praderas/'
 #"./SENTINEL2/Praderas/"

def insert_ts_csv():
    try:
        TSndvi = timeSeries(RANCH_PATH,'NDVI')
        TSgndvi = timeSeries(RANCH_PATH,'GNDVI')
        TSndwigs = timeSeries(RANCH_PATH,'NDWIGS')
        TSndwins = timeSeries(RANCH_PATH,'NDWINS')

        TSndvi.createCSVraw()
        TSgndvi.createCSVraw()
        TSndwigs.createCSVraw()
        TSndwins.createCSVraw()
    except Exception as e:
        Logger.error(f"Error creating CSV {e} ")