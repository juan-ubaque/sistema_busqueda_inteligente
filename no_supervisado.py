import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

# 1. Cargar dataset
df = pd.read_csv("dataset_transporte.csv")

# 2. Codificar variables categóricas
le_trafico = LabelEncoder()
le_clima = LabelEncoder()

df['trafico'] = le_trafico.fit_transform(df['trafico'])
df['clima'] = le_clima.fit_transform(df['clima'])

# 3. Seleccionar variables (SIN variable objetivo)
X = df[['distancia_km', 'trafico', 'clima', 'hora']]

# 4. Crear modelo K-Means
kmeans = KMeans(n_clusters=3, random_state=42)
df['cluster'] = kmeans.fit_predict(X)

# 5. Mostrar resultados
print(df)

# 6. Visualización
plt.scatter(df['distancia_km'], df['hora'], c=df['cluster'])
plt.xlabel("Distancia")
plt.ylabel("Hora")
plt.title("Clusters de transporte")
plt.show()




inertia = []
for k in range(1,6):
    kmeans = KMeans(n_clusters=k)
    kmeans.fit(X)
    inertia.append(kmeans.inertia_)

plt.plot(range(1,6), inertia)
plt.xlabel("Número de clusters")
plt.ylabel("Inercia")
plt.title("Método del codo")
plt.show()