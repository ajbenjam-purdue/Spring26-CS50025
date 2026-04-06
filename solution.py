import pandas as pd
import math, csv, os
from utilities import *
import sqlite3

logging.basicConfig(level=logging.INFO) # Logging

if __name__ == "__main__":
    
    # Clean data
    filenames = ['titles.csv', 'cast.csv', 'people.csv']
    for filename in filenames:
        file = pd.read_csv('data/'+filename, dtype=str) # Read df
        file = file.replace(r'^\s*$|\\N', math.nan, regex=True) # Replace "\N"s and blank cells
        save_csv(file, 'data/'+filename.split('.')[0]+'_cleaned.csv')

    # Category.csv create
    file = pd.read_csv('data/cast_cleaned.csv')
    categories = sorted([str(x) for x in set(file['category'])])
    category_df = pd.DataFrame({"CATEGORY_ID" : [i+1 for i, x in enumerate(categories)], "CATEGORY_NAME" : categories})
    save_csv(category_df, 'data/category.csv')
    
    # Apply map
    category_map = dict(zip(category_df['CATEGORY_NAME'], category_df['CATEGORY_ID']))
    file['category'] = file['category'].map(category_map)
    save_csv(file, 'data/cast_updated.csv')
    
    # Database creation
    con = sqlite3.connect("data/imdb.db")
    cur = con.cursor()
    
    # Setup for sql writing
    tables_to_process = {
        'titles': {
            'titleId': 'text', 'ordering': 'integer', 'title': 'text', 
            'region': 'text', 'language': 'text', 'isOriginalTitle': 'integer'
        },
        'productions': {
            'tconst': 'text', 'titleType': 'text', 'primaryTitle': 'text', 
            'originalTitle': 'text', 'startYear': 'integer', 'endYear': 'integer', 
            'runtimeMinutes': 'integer', 'genres': 'text'
        },
        'ratings': {
            'tconst': 'text', 'averageRating': 'real', 'numVotes': 'integer'
        },
        'people': {
            'nconst': 'text', 'primaryName': 'text', 'birthYear': 'integer', 
            'deathYear': 'integer', 'primaryProfession': 'text', 'knownForTitles': 'text'
        },
        'cast': {
            'tconst': 'text', 'ordering': 'integer', 'nconst': 'text', 
            'category': 'integer', 'job': 'text', 'characters': 'text'
        }
    }

    # For each config:
    for table_name, fields in tables_to_process.items():
        
        # Construct the file path
        csv_file = f'data/{table_name}_updated.csv'
        if not os.path.exists(csv_file): csv_file = f'data/{table_name}_cleaned.csv'
        if not os.path.exists(csv_file): csv_file = f'data/{table_name}.csv'

        logging.info(f"Trying to open {csv_file}...")
        with open(csv_file, 'r', encoding='utf-8', newline='') as f:
            dr = csv.DictReader(f)
            to_db = [tuple(row.values()) for row in dr]
            
            # Create Table
            create_cmd = str(SQL_CREATE_TABLE(table_name, fields))
            cur.execute(create_cmd)
            logging.info(f"Created table {table_name} with {len(fields)} fields")
            
            # Insert Data using the template
            insert_template = str(SQL_INSERT_TEMPLATE(table_name, len(fields)))
            cur.executemany(insert_template, to_db)
            logging.info(f"Executed many with {len(to_db)} item(s).")

    con.commit() # Save & Close
    con.close()