import pandas as pd


# Leer archivo CSV
#df = pd.read_csv("D:\\tempo_ai\\pycourse\\Product_sales.csv")
#print("=== Primeras filas del CSV ===")
#print(df.head())

# Leer archivo Excel
df_excel = pd.read_excel("D:\\tempo_ai\\pycourse\\ibmpycourse\\noprinted.xlsx")
print("\n=== Primeras filas del Excel ===")
#print(df_excel.head())

pols = df_excel[['POLICYNUMBER', 'JOBNUMBER']]
print("\n=== Números de póliza únicos ===")
#print(pols)
print(pols.iloc[0:0])
print(pols.iloc[1:0])
print(pols.iloc[0:2])
print(pols.iloc[1:2])

#este es un comentario de pruebas 
#este es un comentario de pruebas 2
#este es un comentario de pruebas 3
