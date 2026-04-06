import pandas as pd
import logging
from enum import Enum, auto

# Saving wrapper
def save_csv(df:pd.DataFrame, name:str, index:bool=False) -> None:
    try:
        df.to_csv(name, index=index)
        logging.info("Saved dataframe to " + name)
    except Exception as e:
        logging.warning("Failed to save dataframe to " + name + f" ({e})")

# Parent class
class SQL_CFG():
    def __init__(self) -> None:
        pass
    def __str__(self) -> str:
        return "[None]"

# Table Creation Class
class SQL_CREATE_TABLE(SQL_CFG):
    def __init__(self, name:str, columns:dict[str,str]) -> None:
        """A SQL Configuration to hold table metadata

        Args:
            name (str): The name of the table
            columns (dict[str,str]): The columns, arranged in a {column_name : column_type} fashion where column_type is text, integer, real, or blob
        """
        super().__init__()
        self.name = name
        self.columns = columns
    
    def __str__(self) -> str:
        return f"CREATE TABLE {self.name} (" + ", ".join(["{} {}".format(key.upper(), val) for key, val in self.columns.items()]) + ");"

# Table Insertion Class (1 row)
class SQL_INSERT_TABLE_ROW(SQL_CFG):
    def __init__(self, name:str, values:list) -> None:
        """A SQL Configuration to insert data into a table directly

        Args:
            name (str): The name of the table
            values (list): The values, arranged as the table is sequentially
        """
        super().__init__()
        self.name = name
        self.values = values
    
    def __str__(self) -> str:
        return f"INSERT INTO {self.name} VALUES (" + ", ".join(self.values) + ");"

# Table Insertion Class (Template)
class SQL_INSERT_TEMPLATE(SQL_CFG):
    def __init__(self, name:str, column_count:int) -> None:
        """A SQL Configuration to set up insertions of data with templates

        Args:
            name (str): The name of the table
            column_count (int): How many placeholders to expect
        """
        super().__init__()
        self.name = name
        self.column_count = column_count
    
    def __str__(self) -> str:
        placeholders = ", ".join(["?"] * self.column_count)
        return f"INSERT INTO {self.name} VALUES ({placeholders});"