import pandas as pd
from sqlalchemy import create_engine, text

csv_table_relation = [
        {'csv': './SENTINEL2/Praderas/_SYSTEM/NDVItimeseries.csv', 'table': 'Satelite_NDVI'},
        {'csv': './SENTINEL2/Praderas/_SYSTEM/GNDVItimeseries.csv', 'table': 'Satelite_GNDVI'},
        {'csv': './SENTINEL2/Praderas/_SYSTEM/NDWIGStimeseries.csv', 'table': 'Satelite_NDWIG'},
        {'csv': './SENTINEL2/Praderas/_SYSTEM/NDWINStimeseries.csv', 'table': 'Satelite_NDWINS'}
    ]

def insert_iv_data():
    for config in csv_table_relation:
        try:
            print(f"Processing file: {config['csv']} -> {config['table']}")

            df = pd.read_csv(config['csv'])
            df_validated = validate_df(df, config['table'])

            inserted_count = insert_df_to_db(df_validated, config['table'], 'created_at')

            print(f"Inserted {inserted_count} records into {config['table']}.")
        except Exception as e:
            print(f"Error processing file {config['csv']}: {e}")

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
    
    if table == 'Satelite_NDVI':
        df_validated['status'] = 0

    return df_validated

def insert_df_to_db(df: pd.DataFrame, table, date_column='created_at'):
    user = 'postgres'
    password = 'password'
    host = 'localhost'
    port = '5433'
    database = 'monitor'
    
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{database}')

    try:
        with engine.connect() as conn:
            dates_in_db = conn.execute(text(
                f"SELECT DISTINCT {date_column} FROM \"{table}\""
            ))
            existing_dates = {row[0] for row in dates_in_db}

            df_filtered = df[~df[date_column].isin(existing_dates)]

            if df_filtered.empty:
                print("No new records to insert.")
                return 0
            df_filtered.to_sql(
                table,
                engine,
                if_exists='append',
                index=False
            )

            print(f"Inserted {len(df_filtered)} new records into {table}.")
            return len(df_filtered)
    except Exception as e:
        print(f"Error fetching existing dates: {e}")
        return 0
