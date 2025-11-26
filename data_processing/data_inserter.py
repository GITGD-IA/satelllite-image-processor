import os
import pandas as pd
from services.api_service import MonitorCanaApiService
from utils.logger import Logger

PROJECT_ROOT = os.getenv('SIP_WORK_DIRECTORY')
_SYSTEM_PATH = f'/content/drive/MyDrive/SENTINEL2/Praderas/_SYSTEM'

csv_table_relation = [
        {'csv': f'{_SYSTEM_PATH}/NDVItimeseries.csv', 'table': 'Satelite_NDVI'},
        {'csv': f'{_SYSTEM_PATH}/GNDVItimeseries.csv', 'table': 'Satelite_GNDVI'},
        {'csv': f'{_SYSTEM_PATH}/NDWIGStimeseries.csv', 'table': 'Satelite_NDWIG'},
        {'csv': f'{_SYSTEM_PATH}/NDWINStimeseries.csv', 'table': 'Satelite_NDWINS'}
    ]

def insert_iv_data():
    for config in csv_table_relation:
        try:
            Logger.info(f"Processing file: {config['csv']} -> Table: {config['table']}")

            df = pd.read_csv(config['csv'])
            df_validated = validate_df(df, config['table'])

            inserted_count = insert_df_to_db(df_validated, config['table'], 'created_at')

            Logger.info(f"Inserted {inserted_count} records into Table: {config['table']}.")
        except Exception as e:
            Logger.error(f"Error processing file {config['csv']}: {e}")

def validate_df(df: pd.DataFrame, table: str):
    df_validated = pd.DataFrame()

    crop_id = 'd1046622-7bbd-4a7c-a8aa-3af6e9542d8d'

    df_validated['created_at'] = df['date'].astype(str)
    df_validated['crop_id'] = crop_id
    df_validated['count'] = df['count'].astype(int)
    df_validated['scl45'] = df['scl45'].astype(str)
    df_validated['min'] = df['min'].astype(str)
    df_validated['q1'] = df['Q1'].astype(str)
    df_validated['mean'] = df['mean'].astype(str)
    df_validated['q3'] = df['Q3'].astype(str)
    df_validated['max'] = df['max'].astype(str)
    df_validated['path'] = df['path'].astype(str)
    df_validated['std'] = df['std'].astype(str)
    df_validated['range_1_0'] = df['-1_0'].astype(int)  # float64 → integer
    df_validated['range_0_1'] = df['0_.1'].astype(int)   # float64 → integer
    df_validated['range_1_2'] = df['.1_.2'].astype(int)  # float64 → integer
    df_validated['range_2_3'] = df['.2_.3'].astype(int)  # float64 → integer
    df_validated['range_3_4'] = df['.3_.4'].astype(int)  # float64 → integer
    df_validated['range_4_5'] = df['.4_.5'].astype(int)  # float64 → integer
    df_validated['range_5_6'] = df['.5_.6'].astype(int)  # float64 → integer
    df_validated['range_6_7'] = df['.6_.7'].astype(int)  # float64 → integer
    df_validated['range_7_8'] = df['.7_.8'].astype(int)  # float64 → integer
    df_validated['range_8_9'] = df['.8_.9'].astype(int)  # float64 → integer
    df_validated['range_9_1'] = df['.9_1'].astype(int)   # float64 → integer
    
    range_columns = [
    'range_1_0', 'range_0_1', 'range_1_2', 'range_2_3', 
    'range_3_4', 'range_4_5', 'range_5_6', 'range_6_7', 
    'range_7_8', 'range_8_9', 'range_9_1'
    ]

    df_validated['ndvival'] = df_validated[range_columns].values.tolist()

    if table == 'Satelite_NDVI':
        df_validated['status'] = 0

    df_final = df_validated.drop(columns=range_columns)
    
    return df_final

def insert_df_to_db(df: pd.DataFrame, table, date_column='created_at'):
    try:
        Logger.info(f"Fetching existing dates from Table: {table}.")
        satellite_dates = MonitorCanaApiService.get_satellite_dates()
        Logger.info(f"Fetched {len(satellite_dates)} existing dates from Table: {table}.")
    except Exception as e:
        Logger.error(f"Error fetching existing dates: {e}")
        return 0

    existing_dates = {row[0] for row in satellite_dates}

    df_filtered = df[~df[date_column].isin(existing_dates)]

    if df_filtered.empty:
        Logger.info("No new records to insert.")
        return 0
    try:
        Logger.info(f"Inserting {len(df_filtered)} new records into Table: {table}.")
        records = df_filtered.to_dict(orient='records')
        insertados = MonitorCanaApiService.insert_satellite_data(records, table)
        Logger.info(f"Insert response: {insertados['message']}")
    except Exception as e:
        Logger.error(f"Error inserting data into Table: {table}: {e}")
        return 0
    Logger.info(f"Inserted {len(df_filtered)} new records into Table: {table}.")
    return len(df_filtered)

