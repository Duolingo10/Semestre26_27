import matplotlib.pyplot as plt
import numpy as np
from tensorflow.keras.datasets import mnist
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
N_MUESTRAS = 12000

# Cargar MNIST y seleccionar siempre las mismas 12000 imágenes.
(X1, y1), (X2, y2) = mnist.load_data()
X_img = np.concatenate([X1, X2])
y = np.concatenate([y1, y2])
rng = np.random.default_rng(RANDOM_STATE)
indices = rng.choice(len(X_img), N_MUESTRAS, replace=False)
X_img = X_img[indices]
y = y[indices]

# Convertir imágenes de 28 × 28 a 784 características y normalizar.
X = X_img.reshape(len(X_img), -1).astype("float32") / 255.0

# División estratificada de 75 % para entrenamiento y 25 % para prueba.
X_train, X_test, y_train, y_test, img_train, img_test = train_test_split(
    X, y, X_img, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)

# Número de árboles que se desea comparar.
valores_n = [10, 25, 50, 75, 100, 150, 200, 300]
exactitudes = []
errores = []

for n in valores_n:
    modelo = RandomForestClassifier(
        n_estimators=n, random_state=RANDOM_STATE, n_jobs=-1
    )
    modelo.fit(X_train, y_train)
    pred = modelo.predict(X_test)

    acc = accuracy_score(y_test, pred)
    n_errores = int(np.sum(pred != y_test))
    exactitudes.append(acc)
    errores.append(n_errores)

    print(
        f"n_estimators={n:3d}  "
        f"Exactitud={acc:.4f}  "
        f"Mal clasificados={n_errores}"
    )

mejor_indice = int(np.argmax(exactitudes))
mejor_n = valores_n[mejor_indice]
print("\nMejor número de árboles:", mejor_n)
print("Mejor exactitud:", round(exactitudes[mejor_indice], 4))
print("Menor número de errores:", errores[mejor_indice])

plt.figure(figsize=(9, 5))
plt.plot(valores_n, exactitudes, marker="o")
plt.xlabel("Número de árboles")
plt.ylabel("Exactitud")
plt.title("MNIST - Exactitud según el número de árboles")
plt.tight_layout()
plt.savefig("02_mnist_seleccion_numero_arboles_exactitud.png", dpi=150)

plt.figure(figsize=(9, 5))
plt.plot(valores_n, errores, marker="o")
plt.xlabel("Número de árboles")
plt.ylabel("Número de pruebas mal clasificadas")
plt.title("MNIST - Errores según el número de árboles")
plt.tight_layout()
plt.savefig("02_mnist_seleccion_numero_arboles_errores.png", dpi=150)
plt.show()
