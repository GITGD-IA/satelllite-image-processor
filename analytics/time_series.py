import os
import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as dates
#import seaborn as sns

from matplotlib.colors import LinearSegmentedColormap
from scipy.interpolate import make_interp_spline
from osgeo import gdal
from datetime import date
from datetime import datetime, timedelta
from dateutil import relativedelta

from utils.images_processed import save_images_processed, load_images_processed, get_images_processed_path_file
from utils.logger import Logger

from visuals.RGB_VI import rgbvis

class timeSeries:

  def __init__(self, pathCrop, VIname):
    self.pathCrop = pathCrop
    self.VIname = VIname
    self.timeSeries = self.getCSV()
    self.timeSeriesNC = self.getCSVnc()
    self.mask = self.getMask()
    self.maskNaN = self.getMaskNaN()

  def getMask(self):
    mskPath = self.pathCrop + '_SYSTEM/mask.tif'
    imgM = gdal.Open(mskPath) # Mascara binaria del cultivo
    msk = imgM.GetRasterBand(1).ReadAsArray() # Conversión a arreglo
    mask = np.asarray(msk,dtype=np.uint8)
    mask //=255
    return mask

  def getMaskNaN(self):
    mskNaN = self.mask
    mskNaN = np.asarray(mskNaN,dtype=float)
    mskNaN[mskNaN==0] = np.NaN
    return mskNaN

  def getCSV(self):
    file = self.pathCrop + '_SYSTEM/' + self.VIname + 'timeseries.csv'
    if os.path.exists(file):
      df = pd.read_csv(file)
    else:
      data = ["date","count", "scl45",  "min","Q1","mean","Q3","max","path","std"]
      df = pd.DataFrame(columns=data,index=[])
    df = df.set_index('date')
    df.index = pd.to_datetime(df.index,  dayfirst=False)
    return df

  def getCSVnc(self):
    file = self.pathCrop + '_SYSTEM/' + self.VIname + 'timeseriesNoClouds.csv'
    if os.path.exists(file):
      df = pd.read_csv(file)
    else:
      data = ["date","count", "scl45",  "min","Q1","mean","Q3","max","path","std"]
      df = pd.DataFrame(columns=data,index=[])
    df = df.set_index('date')
    df.index = pd.to_datetime(df.index, dayfirst=False)
    return df

  def getMapVI(self,imgSatellite):
    if(self.VIname == 'NDVI'):
      map = imgSatellite.getNDVI()
    elif(self.VIname == 'GNDVI'):
      map = imgSatellite.getGNDVI()
    elif(self.VIname == 'NDWIGS'):
      map = imgSatellite.getNDWIGS()
    elif(self.VIname == 'NDWINS'):
      map = imgSatellite.getNDWINS()
    return map

  def getVIvalues(self,imgSatellite):
    mapVI = self.getMapVI(imgSatellite)
    SCL = imgSatellite.SCL
    # Contabilizar clases 4 y 5 presentes en SCL (vegetacion y no vegetacion)
    sclMask = np.multiply(self.mask,SCL)
    sclMask[sclMask < 4 ] = 0
    sclMask[sclMask > 5 ] = 0
    sclMask[sclMask == 4 ] = 1
    sclMask[sclMask == 5 ] = 1
    cM =  sclMask.reshape(-1)
    freqSCLMask = np.bincount(cM) # Frecuencias clasess 0 y 1 de la mascara SCL
    classes45 = 0
    if( freqSCLMask.size > 1): # Verifica que existan frecuencias 1, es decir las clases 5 y 5 SCL estan presentes
      bM =  self.mask.reshape(-1)
      freqBinaryMask = np.bincount(bM) # Frecuencias clasess 0 y 1 de la mascara binaria
      crop = freqBinaryMask[1]
      vegetation = freqSCLMask[1]
      classes45 = vegetation/crop # Porcentaje de las clases 4 y 5
    # Segementacion de rancho
    croppedMap = np.multiply(self.maskNaN, mapVI) # Utilización de valores NaN para evitar perdida de la clase 0
    values = croppedMap[np.logical_not(np.isnan(croppedMap))] # Elimina valores NaN
    # Transformar DN en dataFrame
    data = { "VIvalues": values.flatten() }
    df = pd.DataFrame(data)
    # Calculo de estadísticas
    stats = df['VIvalues'].describe()
    i = 0
    lstValues = []
    serie = df[df['VIvalues'] < 0 ].count() # Pixeles con valores negativos hasta antes de 0
    lstValues.append(serie['VIvalues'])
    while i < 1: # Pixeles con valores en cada bind del rancho NDVI 0 - 1
      serie = df[(df['VIvalues'] >=  i) & (df['VIvalues'] < (i +.1))].count()
      lstValues.append(serie['VIvalues'])
      i += .1
    data = {
        "created_at":imgSatellite.imgDate.strftime('%Y-%m-%d'),
        "count":stats['count'],
        "scl45": classes45,
        "min":stats['min'],
        "q1":stats['25%'],
        "mean": stats['mean'],
        "q3":stats['75%'],
        "max":stats['max'],
        "path": imgSatellite.folderSatellite,
        "std":  stats['std'],
        "range_1_0": lstValues[0],
        "range_0_1": lstValues[1],
        "range_1_2": lstValues[2],
        "range_2_3": lstValues[3],
        "range_3_4": lstValues[4],
        "range_4_5": lstValues[5],
        "range_5_6": lstValues[6],
        "range_6_7": lstValues[7],
        "range_7_8": lstValues[8],
        "range_8_9": lstValues[9],
        "range_9_1": lstValues[10]
        }
    return data
    

  def addRow(self, new_row: pd.DataFrame):
    df = self.timeSeries
    new_row = new_row.set_index('date')
    new_row.index = pd.to_datetime(new_row.index, dayfirst=False)
    existing_dates = set(df.index)
    new_dates = set(new_row.index)

    duplicated_dates = existing_dates.intersection(new_dates)
    if duplicated_dates:
      df_filtered = new_row[~new_row.index.isin(existing_dates)]
    else:
      df_filtered = new_row
    self.timeSeries = pd.concat([df, df_filtered])

  def addRowNC(self, new_row):
    df = self.timeSeriesNC
    new_row = new_row.set_index('date')
    new_row.index = pd.to_datetime(new_row.index, dayfirst=False)
    self.timeSeriesNC = pd.concat([df, new_row])

  def saveTS(self,data, TSsufix):
    df = data
    df.to_csv(self.pathCrop + '_SYSTEM/'+ self.VIname + TSsufix, encoding='utf-8')

  def removeClouds(self,dfNDVI, df):
    #print(len(dfNDVI))
    for i in range(len(dfNDVI)): # Recorre cada registro de la serie de tiempo
      minval = dfNDVI.iloc[i,2] # Valor mínimo del registro
      #print(minval)
      if(minval < 0): # Los valores negativos inidcan oclusión por nubes
        rgb_ndvi = rgbvis(self.pathCrop,df.iloc[i,7],10) # Carga imagen satelital
        mapVI = self.getMapVI(rgb_ndvi) # Obtiene mapa NDVI
        # Genera mascara de nubes
        sclMask = np.multiply(self.mask,  rgb_ndvi.getSCL())
        sclMask[sclMask < 8 ] = 1
        sclMask[sclMask > 9 ] = 1
        sclMask[sclMask == 8 ] = 0 # Clase 8 SCL nubes baja probalidad
        sclMask[sclMask == 9 ] = 0 # Clase 9 SCL nubes alta probalidad
        sclMask = np.asarray(sclMask,dtype=float)
        sclMask[sclMask == 0 ] = np.NaN
        cloudMask = np.multiply(self.maskNaN, sclMask) # Mascara de nubes con valores NaN evita perdida de la clase 0
        # Segmentacion de rancho con la mascara de nubes
        croppedMap = np.multiply(cloudMask, mapVI)
        values = croppedMap[np.logical_not(np.isnan(croppedMap))] # Elimina valores NaN
        print(df.iloc[i,7])
        print(values)
        print(type(values))
        print(df.iloc[i,0])
        if(len(values) <= df.iloc[i,0]/2):
          values = np.array([])
        # Calculo de estadisticos con los valores despues de remover las nubes
        data = { "VIvalues": values.flatten() }
        dfclean = pd.DataFrame(data)
        stats = dfclean['VIvalues'].describe()
        idx = 0
        lstValues = []
        serie = dfclean[dfclean['VIvalues'] < 0 ].count()
        lstValues.append(serie['VIvalues'])
        while idx < 1:
          serie = dfclean[(dfclean['VIvalues'] >=  idx) & (dfclean['VIvalues'] < (idx +.1))].count()
          lstValues.append(serie['VIvalues'])
          idx += .1
        # Actualizacion de regitro con valores estadísticos nuevos
        df.iloc[i,0] = stats['count']
        df.iloc[i,2] = stats['min']
        df.iloc[i,3] = stats['25%']
        df.iloc[i,4] = stats['mean']
        df.iloc[i,5] = stats['75%']
        df.iloc[i,6] = stats['max']
        df.iloc[i,8] = stats['std']
        df.iloc[i,9] = lstValues[0]
        df.iloc[i,10] = lstValues[1]
        df.iloc[i,11] = lstValues[2]
        df.iloc[i,12] = lstValues[3]
        df.iloc[i,13] = lstValues[4]
        df.iloc[i,14] = lstValues[5]
        df.iloc[i,15] = lstValues[6]
        df.iloc[i,16] = lstValues[7]
        df.iloc[i,17] = lstValues[8]
        df.iloc[i,18] = lstValues[9]
        df.iloc[i,19] = lstValues[10]
        #print(stats)
    #return df

  def createCSVraw(self, img_path:str):
    ranch_path = self.pathCrop
    periodos = os.listdir(ranch_path)
    
    for year in periodos:
        if not(year.isnumeric()):
           continue
        
        images_to_add = []

        imgFolders = os.listdir(ranch_path + year)

        processed_images_file = get_images_processed_path_file(self.VIname)
        images_processed = load_images_processed(processed_images_file)

        if not images_processed:
          images_to_add = imgFolders
        else:
          images_to_add = list(set(imgFolders) - images_processed  )
        if len(images_to_add) > 0:
          Logger.info(f"Images to add: {images_to_add} for {self.VIname} from year {year}")

        for folder in images_to_add:
            map_path = ranch_path + year +'/'+folder + '/'
            contour = 10
            rgb_ndvi = rgbvis(ranch_path,map_path,contour)
            img_date = pd.to_datetime(rgb_ndvi.imgDate)
            ts_df_dates = self.timeSeries.index
            if img_date in ts_df_dates:
                Logger.info(f"Date {img_date} already exists in the {self.VIname} time series. Skipping.")
            else:
              Logger.info(f"Adding new date to time series: {img_date}")
              self.addRow(self.getVIvalues(rgb_ndvi))
            save_images_processed(folder, processed_images_file)
    self.saveTS(self.timeSeries,'timeseries.csv')

  def graphTS(self, TSdata):
    df = TSdata
    #df = df.set_index('date')
    #df.index = pd.to_datetime(df.index, infer_datetime_format=True)
    df.sort_index()
    minvalue = df.loc[:]['min']
    meanvalue = df.loc[:]['mean']
    maxvalue = df.loc[:]['max']

    fig, ax = plt.subplots(figsize=(16, 5))
    minvalue.plot(ax=ax, label='Min', title='Serie de Tiempo ' + self.VIname)
    meanvalue.plot(ax=ax, label='Mean')
    maxvalue.plot(ax=ax, label='Max')
    ax.legend(['Min', 'Mean','Max'])
    plt.show()

  def createCSVNoClouds(self):
    dfVI = self.timeSeries.copy()
    file = self.pathCrop + '_SYSTEM/' + 'NDVItimeseries.csv'
    if os.path.exists(file):
      dfNDVI = pd.read_csv(file)
      dfNDVI = dfNDVI.set_index('date')
      dfNDVI.index = pd.to_datetime(dfNDVI.index, dayfirst=False)
      self.removeClouds(dfNDVI,dfVI)
      self.saveTS(dfVI,'timeseriesNoClouds.csv')

  def plotCleanTS(self, dataTS, phenological = False):
    dfincomplete = dataTS.copy()
    dfincomplete = dfincomplete[~dfincomplete.index.duplicated()]
    dfincomplete = dfincomplete.sort_index()

    # Crear fechas faltantes en rangos de 5 días
    r = pd.date_range(start=dfincomplete.index.min(), end=dfincomplete.index.max(),freq="5D")
    df = dfincomplete.reindex(r) ##.rename_axis('date').reset_index()
    # Interpolación cúbica para los valores NaN
    #df = df2.interpolate(method='cubic', axis=0)
    df['min'] = df['min'].interpolate(method='cubic', axis=0)
    df['mean'] = df['mean'].interpolate(method='cubic', axis=0)
    df['max'] = df['max'].interpolate(method='cubic', axis=0)
    # Moving average para suavisar valores
    df['min'] = df['min'].rolling(window=9).mean()
    df['mean'] = df['mean'].rolling(window=9).mean()
    df['max'] = df['max'].rolling(window=9).mean()

    # Extraer los valores menores, promedio y mayores
    minvalue = df['min']
    meanvalue = df['mean']
    maxvalue = df['max']
    # Convertir en arreglos los valores anteriores
    date_np = np.array(df.index)
    value_np_min = np.array(minvalue.fillna(0))
    value_np_mean = np.array(meanvalue.fillna(0))
    value_np_max = np.array(maxvalue.fillna(0))
    date_num = dates.date2num(date_np)
    # Calcular los años que se estan representando
    diff = relativedelta.relativedelta(df.index.max(), df.index.min())
    ciclos = diff.years + 1
    # Interpolacion spline para generar puntos intermedios y obtener una grafica con mayor suavidad
    date_num_smooth = np.linspace(date_num.min(), date_num.max(), ciclos * 365)
    splmin = make_interp_spline(date_num, value_np_min, k=3)
    splmean = make_interp_spline(date_num, value_np_mean, k=3)
    splmax = make_interp_spline(date_num, value_np_max, k=3)

    value_np_min_smooth = splmin(date_num_smooth)
    value_np_mean_smooth = splmean(date_num_smooth)
    value_np_max_smooth = splmax(date_num_smooth)

    fig, ax = plt.subplots(figsize=(16, 5))
    plt.plot(dates.num2date(date_num_smooth), value_np_min_smooth,  label='Min')
    plt.plot(dates.num2date(date_num_smooth), value_np_mean_smooth,  label='Mean')
    plt.plot(dates.num2date(date_num_smooth), value_np_max_smooth,  label='Max')
    ax.title
    ax.legend(['Min', 'Mean','Max'])

    if(phenological):
      pdPheno = self.getPhenoVal(df)
      x = np.array(pd.concat([pdPheno['sos'], pdPheno['pos']]))
      y = np.array(pd.concat([pdPheno['sos_val'], pdPheno['pos_val']]))
      plt.plot(x, y, "o")

    plt.show()
    return(df)


  def getPhenoVal(self,dfGraphic,cleanData = True ):
    df = dfGraphic.copy()
    if(not cleanData):
      df = df[~df.index.duplicated()]
      df = df.sort_index()
      # Crear fechas faltantes en rangos de 5 días
      r = pd.date_range(start=df.index.min(), end=df.index.max(),freq="5D")
      df = df.reindex(r) ##.rename_axis('date').reset_index()
      df['mean'] = df['mean'].interpolate(method='cubic', axis=0)
      df['mean']= df['mean'].rolling(9).mean()
    df.insert(loc = 0, column='date', value= df.index)
    df = df.set_index(df.index.year)
    df.index.name='Año'
    valMinMax = df.groupby("Año")[["date","mean"]].apply(self.getMax)
    res = valMinMax.dropna()
    lstPhenological = []
    for i in range(len(res)):
      sos = res.iloc[i,1]
      eos = np.NaN
      pos = res.iloc[i,3]
      diasCiclo = np.NaN
      senescence = np.NaN
      if( i < len(res)-1):
        eos = res.iloc[i+1,1]
        diasCiclo = (eos - sos) / timedelta(days=1)
        senescence = (eos - pos) / timedelta(days=1)
      greenUp = (pos - sos) / timedelta(days=1)
      data = {
      'ciclo':res.index[i][0],
      'sos':sos,
      'sos_val':res.iloc[i,0],
      'pos': pos,
      'pos_val': res.iloc[i,2],
      'eos':eos,
      'duracion_ciclo': diasCiclo,
      'green_up': greenUp,
      'senescence': senescence
      }
      lstPhenological.append(data)
    dfPhenologial = pd.DataFrame(lstPhenological)
    return(dfPhenologial)

  def getMax(self,subDF):
    subDF = subDF.set_index('date')
    minval = subDF['mean'].min()
    mindate = subDF['mean'].idxmin()
    maxval = subDF['mean'].max()
    maxdate = subDF['mean'].idxmax()

    data = {
      'ValMin': [minval],
      'ValMinDate': [mindate],
      'ValMax': [maxval],
      'ValMaxDate': [maxdate],
    }
    return(pd.DataFrame(data))