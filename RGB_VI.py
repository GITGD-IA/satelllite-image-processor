import os
import re
from osgeo import gdal
from datetime import date
import numpy as np

from skimage import exposure

import matplotlib.pyplot as plt
from matplotlib.pyplot import figure
from matplotlib import colors
from matplotlib import ticker
from matplotlib.colors import LinearSegmentedColormap, ListedColormap

class rgbvis:

  def __init__(self, pathCrop,pathfolderImage, contour):
    self.folderCrop = pathCrop
    self.folderSatellite = pathfolderImage
    self.contour = contour
    self.imgPaths = self.getImgsPaths()
    self.imgDate = self.getImgDate()
    self.RED = self.getREDarray()
    self.BLUE = self.getBLUEarray()
    self.GREEN = self.getGREENarray()
    self.RE5 = self.getRE5array()
    self.RE6 = self.getRE6array()
    self.RE7 = self.getRE7array()
    self.NIR = self.getNIRarray()
    self.SWIR = self.getSWIRarray()
    self.RGB = self.getRGBarray()
    self.NDVI = self.getNDVIarray()
    self.GNDVI = self.getGNDVIarray()
    self.NDWIGS = self.getNDWIGSarray()
    self.NDWINS = self.getNDWINSarray()
    self.BRIGHTNESS = self.getBRIGHTNESSarray()
    self.SCL = self.getSCLarray()
    self.ImgH = self.RGB.shape[0]
    self.ImgW = self.RGB.shape[1]

    self.colorsV = ['red', 'orangered','orange', 'yellow', 'green']
    self.colorsW = ['red', 'orange', 'white', 'lightsteelblue', 'cornflowerblue']
    self.colorsB = ['black', 'gray', 'silver', 'whitesmoke', 'white']

  def getImgDate(self):
    subfolders = self.folderSatellite.split('/')
    stringFolderSentinel2 = subfolders[-2]
    partsSentinel2 = stringFolderSentinel2.split('_')
    stringDate = partsSentinel2[2]
    year = int(stringDate[0:4])
    month = int(stringDate[4:6])
    day = int(stringDate[6:8])
    imgDate = date(year,month,day)
    return imgDate

  def getImgsPaths(self):
    paths = {'bandR':'','bandG':'','bandB':'','bandRE5':'', 'bandRE7':'', 'bandRE7':'', 'bandNIR':'', 'bandSWIR':'','bright':'','ndvi':'','gndvi':'','ndwiGS':'','ndwiNS':'','scl':''}
    data_path = self.folderSatellite
    
    imgs = os.listdir(data_path)
    
    for img in imgs:
      if (re.findall(r'^\w*B04_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B04.(?:tif|jp2|TIF)$', img)):
        paths['bandR'] = data_path + img
      if (re.findall(r'^\w*B03_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B03.(?:tif|jp2|TIF)$', img)):
        paths['bandG'] = data_path + img
      if (re.findall(r'^\w*B02_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B02.(?:tif|jp2|TIF)$', img)):
        paths['bandB'] = data_path + img
      if (re.findall(r'^\w*B05_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B05.(?:tif|jp2|TIF)$', img)):
        paths['bandRE5'] = data_path + img
      if (re.findall(r'^\w*B06_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B06.(?:tif|jp2|TIF)$', img)):
        paths['bandRE6'] = data_path + img
      if (re.findall(r'^\w*B07_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B07.(?:tif|jp2|TIF)$', img)):
        paths['bandRE7'] = data_path + img
      if (re.findall(r'^\w*B08_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B08.(?:tif|jp2|TIF)$', img)):
        paths['bandNIR'] = data_path + img
      if (re.findall(r'^\w*B12_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10B12.(?:tif|jp2|TIF)$', img)):
        paths['bandSWIR'] = data_path + img
      if (re.findall(r'^\w*SCL_10m.(?:tif|jp2|TIF)$', img) or re.findall(r'^\w*R10SCL.(?:tif|jp2|TIF)$', img)):
        paths['scl'] = data_path + img
      if re.findall(r'^\w*BRIGHT\w*\.(?:tif|jp2|TIF)$', img):
        paths['bright'] = data_path + img
      if re.findall(r'^\w*NDVI\w*\.(?:tif|jp2|TIF)$', img):
        paths['ndvi'] = data_path + img
      if re.findall(r'^\w*GNDVI\w*\.(?:tif|jp2|TIF)$', img):
        paths['gndvi'] = data_path + img
      if re.findall(r'^\w*NDWI_GS\w*\.(?:tif|jp2|TIF)$', img):
        paths['ndwiGS'] = data_path + img
      if re.findall(r'^\w*NDWI_NS\w*\.(?:tif|jp2|TIF)$', img):
        paths['ndwiNS'] = data_path + img
    
    return paths

  def getRGB(self):
    return self.RGB

  def getNDVI(self):
    return self.NDVI

  def getNDWIGS(self):
    return self.NDWIGS

  def getNDWINS(self):
    return self.NDWINS

  def getGNDVI(self):
    return self.GNDVI

  def getBRIGHTNESS(self):
    return self.BRIGHTNESS

  def getSCL(self):
    return self.SCL

  def getRED(self):
    return self.RED

  def getBLUE(self):
    return self.BLUE

  def getGREEN(self):
    return self.GREEN

  def getRE5(self):
    return self.RE5

  def getRE6(self):
    return self.RE6

  def getRE7(self):
    return self.RE7

  def getNIR(self):
    return self.NIR

  def getSWIR(self):
    return self.SWIR

  def getNDVIarray(self):
    imgNDVI = gdal.Open(self.imgPaths['ndvi']) #  'NDVI'
    return(imgNDVI.GetRasterBand(1).ReadAsArray())

  def getGNDVIarray(self):
    imgGNDVI = gdal.Open(self.imgPaths['gndvi']) #  'GNDVI'
    return(imgGNDVI.GetRasterBand(1).ReadAsArray())

  def getNDWINSarray(self):
    imgNDWI = gdal.Open(self.imgPaths['ndwiNS']) #  'NDWINS'
    return(imgNDWI.GetRasterBand(1).ReadAsArray())

  def getNDWIGSarray(self):
    imgNDWI = gdal.Open(self.imgPaths['ndwiGS']) #  'NDWIGS'
    return(imgNDWI.GetRasterBand(1).ReadAsArray())

  def getBRIGHTNESSarray(self):
    imgBRIGHTNESS = gdal.Open(self.imgPaths['bright']) #  'BRIGHTNESS'
    return(imgBRIGHTNESS.GetRasterBand(1).ReadAsArray())

  def getSCLarray(self):
    imgSCL = gdal.Open(self.imgPaths['scl']) #  'SCL'
    return(imgSCL.GetRasterBand(1).ReadAsArray())

  def getREDarray(self):
    imgRED = gdal.Open(self.imgPaths['bandR']) #  'Red'
    return(imgRED.GetRasterBand(1).ReadAsArray())

  def getBLUEarray(self):
    imgBLUE = gdal.Open(self.imgPaths['bandB']) # 'Blue'
    return(imgBLUE.GetRasterBand(1).ReadAsArray())

  def getGREENarray(self):
    imgGREEN = gdal.Open(self.imgPaths['bandG']) # 'Green'
    return(imgGREEN.GetRasterBand(1).ReadAsArray())

  def getRE5array(self):
    imgRE5 = gdal.Open(self.imgPaths['bandRE5']) # 'Green'
    return(imgRE5.GetRasterBand(1).ReadAsArray())

  def getRE6array(self):
    imgRE6 = gdal.Open(self.imgPaths['bandRE6']) # 'Green'
    return(imgRE6.GetRasterBand(1).ReadAsArray())

  def getRE7array(self):
    imgRE7 = gdal.Open(self.imgPaths['bandRE7']) # 'Green'
    return(imgRE7.GetRasterBand(1).ReadAsArray())

  def getNIRarray(self):
    imgNIR = gdal.Open(self.imgPaths['bandNIR']) # 'Green'
    return(imgNIR.GetRasterBand(1).ReadAsArray())

  def getSWIRarray(self):
    imgSWIR = gdal.Open(self.imgPaths['bandSWIR']) # 'Green'
    return(imgSWIR.GetRasterBand(1).ReadAsArray())

  def getRGBarray(self):
    # obtenemos los mapas de imágenes
    '''
    print("Paths:",self.imgPaths)
    imgRED = gdal.Open(self.imgPaths['bandR']) #  'Red'
    imgGREEN = gdal.Open(self.imgPaths['bandG']) # 'Green'
    imgBLUE = gdal.Open(self.imgPaths['bandB']) # 'Blue'
    bR = imgRED.GetRasterBand(1).ReadAsArray() # RED
    bG = imgGREEN.GetRasterBand(1).ReadAsArray() # GREEN
    bB = imgBLUE.GetRasterBand(1).ReadAsArray() # BLUE
    '''
    bRc = self.normImgSentinel2(self.getRED())
    bGc = self.normImgSentinel2(self.getGREEN())
    bBc = self.normImgSentinel2(self.getBLUE())

    return (np.dstack((bRc,bGc,bBc)))

  def RGBequalized(self):
    imgRaw = self.outlineAdjust(self.RGB)
    p2, p98 = np.percentile(imgRaw, (2,98))
    image = exposure.rescale_intensity(imgRaw, in_range=(p2, p98))
    return(image)

  def normImgSentinel2(self,map):
    ecualizer = 0
    dateLimit = date(2022,1,25)
    if (self.imgDate >= dateLimit):
      ecualizer = 1000
    return((map-ecualizer )/10000)

  def outlineAdjust(self,img):
    height = self.ImgH
    width = self.ImgW
    start = self.contour
    endRow = height - start
    endColumn = width - start
    return(img[start:endRow,start:endColumn])

  def printRGB(self,img, saved=False):
    rgb = self.outlineAdjust(img)
    fig, ax = plt.subplots(1, 1, figsize=(10, 8), constrained_layout=False)
    plt.ion()
    plt.axis('off')
    #ax.set_title('Fecha Satelite: ' + str(self.imgDate), fontsize=15, fontweight='bold')
    ax.imshow(rgb)
    if(saved):
      plt.close(fig)
      fig.savefig(self.folderCrop + '_SYSTEM/TEMP/rgb_'+ str(self.imgDate) + '.png', dpi=300, bbox_inches='tight')
    else:
      plt.show()

  def create_colormap(self, *args):
    return LinearSegmentedColormap.from_list(name='custom1', colors=args)

  def create_colorbar(self, fig, image, ax):
    position = ax.inset_axes([1.05, 0, 0.05,1])
    norm = colors.Normalize(vmin=-1.0, vmax=1.0)
    cbar = plt.colorbar(image,ax=ax, cax=position,orientation='vertical', norm=norm)
    cbar.ax.tick_params(labelsize=6)
    tick_locator = ticker.MaxNLocator(nbins=11)
    cbar.locator = tick_locator
    cbar.update_ticks()

  def printVI(self,mapType, saved = False):
    if(mapType == 1):
      vitype = "ndvi_"
      imgAdjusted = self.outlineAdjust(self.NDVI)
      cmap = self.create_colormap(*self.colorsV)
    if(mapType == 2):
      vitype = "gndvi_"
      imgAdjusted = self.outlineAdjust(self.GNDVI)
      cmap = self.create_colormap(*self.colorsV)
    elif(mapType == 3):
      vitype = "ndwigs_"
      imgAdjusted = self.outlineAdjust(self.NDWIGS)
      cmap = self.create_colormap(*self.colorsW)
    elif(mapType == 4):
      vitype = "ndwins_"
      imgAdjusted = self.outlineAdjust(self.NDWINS)
      cmap = self.create_colormap(*self.colorsW)
    elif(mapType == 5):
      vitype = "brightness_"
      imgAdjusted = self.outlineAdjust(self.BRIGHTNESS)
      cmap = self.create_colormap(*self.colorsB)

    fig = plt.figure(figsize=(10,8))
    plt.ion()
    ax = fig.add_subplot(111)
    image = ax.imshow(imgAdjusted, cmap=cmap)
    plt.axis('off')
    self.create_colorbar(fig, image, ax)
    if(saved):
      plt.close(fig)
      fig.savefig(self.folderCrop + '_SYSTEM/TEMP/'+ vitype + str(self.imgDate), dpi=300, bbox_inches='tight')
    else:
      plt.show()

  def printVI_discrete(self,mapType, saved = False):
    if(mapType == 1):
      vitype = "ndvi_"
      imgAdjusted = self.outlineAdjust(self.NDVI)
      cmap = ListedColormap(self.colorsV)
    if(mapType == 2):
      vitype = "gndvi_"
      imgAdjusted = self.outlineAdjust(self.GNDVI)
      cmap = ListedColormap(self.colorsV)
    elif(mapType == 3):
      vitype = "ndwigs_"
      imgAdjusted = self.outlineAdjust(self.NDWIGS)
      cmap = ListedColormap(self.colorsW)
    elif(mapType == 4):
      vitype = "ndwins_"
      imgAdjusted = self.outlineAdjust(self.NDWINS)
      cmap = ListedColormap(self.colorsW)
    elif(mapType == 5):
      vitype = "brightness_"
      imgAdjusted = self.outlineAdjust(self.BRIGHTNESS)
      cmap = ListedColormap(self.colorsB)

    fig, ax = plt.subplots(1, 1, figsize=(10, 8), constrained_layout=False)
    plt.ion()
    plt.axis('off')
    bounds = np.array([-1.0, 0, 0.3,0.5, 0.7, 1])
    norm = colors.BoundaryNorm(boundaries=bounds, ncolors=5)
    image = ax.imshow(imgAdjusted, norm=norm, cmap = cmap)
    position = ax.inset_axes([1.05, 0, 0.05,1])
    fig.colorbar(image, ax=ax, cax = position, orientation='vertical')
    if(saved):
      plt.close(fig)
      fig.savefig(self.folderCrop + '_SYSTEM/TEMP/'+ vitype + str(self.imgDate) + '_D.png', dpi=300, bbox_inches='tight')
    else:
      plt.show()

  def printSCL(self):
    imgAdjusted = self.outlineAdjust(self.SCL)
    fig, ax = plt.subplots(1, 1, figsize=(10, 8), constrained_layout=False)
    plt.axis('off')
    bounds = np.array([0,1,2, 3, 4,5,6,7,8,9,10,11,12])
    norm = colors.BoundaryNorm(boundaries=bounds, ncolors=12)
    cmap = ListedColormap(['black','red','dimgrey','brown','green','yellow','darkblue','darkgrey','gainsboro','white','skyblue','magenta'])
    image = ax.imshow(imgAdjusted, norm=norm, cmap = cmap )
    position = ax.inset_axes([1.05, 0, 0.05,1])
    cbar = fig.colorbar(image, ax=ax, cax = position, orientation='vertical')
    cbar.ax.tick_params(labelsize=6)
    tick_locator = ticker.MaxNLocator(nbins=12)
    cbar.locator = tick_locator
    cbar.update_ticks()
    plt.show()