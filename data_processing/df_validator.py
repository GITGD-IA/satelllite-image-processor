import os

def validate_dict(data: dict, table:str) -> dict:
    crop_id = 'd1046622-7bbd-4a7c-a8aa-3af6e9542d8d'

    base_path = '/content/drive/MyDrive/'

    dict_validated = {}
    dict_validated['created_at'] = data['created_at']
    dict_validated['count'] = data['count']
    dict_validated['crop_id'] = crop_id
    dict_validated['scl45'] = str(data['scl45'])
    dict_validated['min'] = str(data['min'])
    dict_validated['q1'] = str(data['q1'])
    dict_validated['mean'] = str(data['mean'])
    dict_validated['q3'] = str(data['q3'])
    dict_validated['max'] = str(data['max'])

    raw_path = str(data['path'])

    if not raw_path.startswith(base_path):
        clean_path = raw_path.lstrip('/')
        dict_validated['path'] = os.path.join(base_path, clean_path)
    else:
        dict_validated['path'] = raw_path
    
    dict_validated['std'] = str(data['std'])

    dict_validated['range_1_0'] = int(data['range_1_0'])  # float64 → integer
    dict_validated['range_0_1'] = int(data['range_0_1'])   # float64 → integer
    dict_validated['range_1_2'] = int(data['range_1_2'])  # float64 → integer
    dict_validated['range_2_3'] = int(data['range_2_3'])  # float64 → integer
    dict_validated['range_3_4'] = int(data['range_3_4'])  # float64 → integer
    dict_validated['range_4_5'] = int(data['range_4_5'])  # float64 → integer
    dict_validated['range_5_6'] = int(data['range_5_6'])  # float64 → integer
    dict_validated['range_6_7'] = int(data['range_6_7'])  # float64 → integer
    dict_validated['range_7_8'] = int(data['range_7_8'])  # float64 → integer
    dict_validated['range_8_9'] = int(data['range_8_9'])  # float64 → integer
    dict_validated['range_9_1'] = int(data['range_9_1'])   # float64 → integer

    dict_validated['ndvival'] = [
        dict_validated['range_1_0'],
        dict_validated['range_0_1'],
        dict_validated['range_1_2'],
        dict_validated['range_2_3'],
        dict_validated['range_3_4'],
        dict_validated['range_4_5'],    
        dict_validated['range_5_6'],
        dict_validated['range_6_7'],
        dict_validated['range_7_8'],
        dict_validated['range_8_9'],
        dict_validated['range_9_1']
    ]

    if table == 'Satelite_NDVI':
        dict_validated['status'] = 0

    return dict_validated