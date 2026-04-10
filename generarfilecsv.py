import pandas as pd

data = {
    'ClienteID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2],
    'Edad': [25.0, 30.0, 40.0, 35.0, None, 50.0, 60.0, 25.0, 30.0, 40.0, 25.0, 30.0],
    'Ingreso': [50000.0, 60000.0, None, 70000.0, 80000.0, 55000.0, 65000.0, 50000.0, 60000.0, None, 50000.0, 60000.0],
    'Compra': [1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0],
    'Signo': ['Leo', 'Piscies', 'Leo', 'Libra', 'Sagitarius', 'Scorpio', 'Aries', 'Cancer', 'Capricorn', 'Acuarius', 'Leo', 'Piscies']
}

df= pd.DataFrame(data)
df.to_csv("clientes.csv", index=False)
print('se generó con éxito el archivo')