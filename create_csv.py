from time_series import timeSeries

ranch_path = "./SENTINEL2/Praderas/"

def insert_ts_csv():
    TSndvi = timeSeries(ranch_path,'NDVI')
    TSgndvi = timeSeries(ranch_path,'GNDVI')
    TSndwigs = timeSeries(ranch_path,'NDWIGS')
    TSndwins = timeSeries(ranch_path,'NDWINS')

    TSndvi.createCSVraw()
    TSgndvi.createCSVraw()
    TSndwigs.createCSVraw()
    TSndwins.createCSVraw()