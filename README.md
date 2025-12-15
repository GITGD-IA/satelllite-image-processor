<h1>Satellite Image Processor</h1>
El proyecto Satellite Image Processor esta pensado para automatizar tareas en el procesamiento de imagenes satelitales <br>
Puede monitorear carpetas y luego procesar los datos para insertalos en la base de datos que se desee. <br>

<h2>Pasos de instalacion 🛠️:</h2>
<ul>
  <li>1.- Descarga el respositorio en tu maquina local </li> <br>
  
  ```
  
  git  clone git@github.com:EAhumada08/satellite-image-processor.git

  ```

 <li>2.- Crear la siguiente estructura dentro del directorio SENTINEL2/Praderas</li> <br>
       SENTINEL2/Praderas <br>
        ├── 2018 <br>
        ├── 2019 <br>
        ├── 2020 <br>
        ├── 2021 <br>
        ├── 2022 <br>
        ├── 2023 <br>
        ├── 2024 <br>
 
</ul>
<br>
<li>* En cada carpeta por año, van las imagenes satelitales en carpetas .SAFE, aqui se deben colocal para ser procesadas</li>
├── 2025 <br>
│   ├── S2B_MSIL2A_20250818T165849_N0511_R069_T14QMK_20250818T221655.SAFE <br>
│   │   ├── T14QMK_20250818T165849_AOT_10m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_AOT_20m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B01_20m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B02_10m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B02_20m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B03_10m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B03_20m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B04_10m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B04_20m.jp2 <br>
│   │   ├── T14QMK_20250818T165849_B05_10m.jp2 <br>

<li>3.- Dentro de la carpeta SENTINEL2/ crear la carpeta compressed_files, para almacenar archivos comprimidos</li>
<br>
<li>* Se debe configurar el archivo: GDAL-3.5.2-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl, dependiendo el sistema operativo  la ruta donde este, cambiarla si es necesario en el archivo requirements.txt</li> <br>
<li>4.- Crear el entorno virtual usando el archivo requirements.txt</li><br>
<li>5.- Ejecutar el archivo main.py desde la raiz del proyecto</li>
