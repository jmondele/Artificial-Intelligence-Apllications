
import pandas as pd
import numpy as np

def get_requirements():
    print("""
Pandas DataFrames and Series Data Structures

Program Requirements:
Developer: Jose mon
1. Working with pandas DataFrames and Series data structures, for tabular data handling.
2. DataFrame: Two-dimensional labeled data structure (i.e., rows/cols).
3. DataFrame: Series collection. Each column is Series sharing same index.
4. Isolating rows and columns.
5. Series: One-dimensional labeled array.
6. Working with Boolean data.""")

def code():
      print(f"Print pandas version:\n",pd.__version__)
      df = pd.read_csv('us_data.csv')
      
      print(f"Display data:",df)
      
      print(f"Display type:\n",type(df))
      print(f"Print Boolean data:\n")
      bool_df = df.map(lambda x: x > 20 if isinstance(x, (int, float)) else False)
      print(bool_df)
      print(f"Display type:\n",type(bool_df))
      print(f"Print Boolean cols:\n", bool_df.columns)
      print(f"Display type:\n",type(bool_df.columns))
      print(f"Print Boolean total:\n", bool_df.sum())
      print(f"Display type:\n",type(bool_df.sum()))
      print(f"Print sqaure miles as series:\n", df['total square miles'])
      print(f"Display type:\n",type(df['total square miles']))
      print(f"Print number of states with 100,000 or more sqaure miles:\n",
            df[df['total square miles'] >= 100000].shape[0])
      print(f"Display type:\n",type(df[df['total square miles'] >= 100000].shape[0]))
      print(f"Display yout_bool type using 'values' attribute:\n",
            bool_df.values)
      print("Display Numpy array using 'values' attribute:")
      print(np.array(bool_df.values))
      print(f"Print total number of states with two-letter abbreviation == to 'De':")
      print(df[df['Abbreviations'] == 'DE'].shape[0])
      
      


      


