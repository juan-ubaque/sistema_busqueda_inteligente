import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

# 1. Cargar dataset
df = pd.read_csv("dataset_transporte.csv")

# 2. Convertir texto a números
le_trafico = LabelEncoder()
le_clima = LabelEncoder()

df['trafico'] = le_trafico.fit_transform(df['trafico'])
df['clima'] = le_clima.fit_transform(df['clima'])

# 3. Definir variables
X = df[['distancia_km', 'trafico', 'clima', 'hora']]
y = df['tiempo_min']

# 4. Dividir datos
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# 5. Crear modelo
modelo = DecisionTreeRegressor()
modelo.fit(X_train, y_train)

# 6. Evaluar
predicciones = modelo.predict(X_test)
error = mean_absolute_error(y_test, predicciones)

print("Error promedio:", error)

# 7. Predicción nueva
nuevo = [[6, 2, 1, 9]]  # distancia, trafico, clima, hora
resultado = modelo.predict(nuevo)

print("Tiempo estimado:", resultado[0])




plt.figure(figsize=(10,6))
plot_tree(modelo, filled=True)
plt.show()
