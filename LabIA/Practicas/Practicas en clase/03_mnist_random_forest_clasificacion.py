from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from tensorflow.keras.datasets import mnist
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score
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

# Primer valor con la mejor exactitud en la práctica 02.
N_ESTIMATORS = 150
modelo = RandomForestClassifier(
    n_estimators=N_ESTIMATORS, random_state=RANDOM_STATE, n_jobs=-1
)
modelo.fit(X_train, y_train)
pr = modelo.predict(X_test)

aciertos = int(np.sum(pr == y_test))
print(f"== Random Forest MNIST ({N_ESTIMATORS} árboles) ==")
print(f"Total: {len(y_test)} | Aciertos: {aciertos} | Errores: {len(y_test) - aciertos}")
print(f"Exactitud: {accuracy_score(y_test, pr):.4f}")

ac, er = [], []
for digito in range(10):
    mascara = y_test == digito
    exactitud = accuracy_score(y_test[mascara], pr[mascara])
    ac.append(exactitud)
    er.append(1 - exactitud)
    print(f"Clase {digito}: Exactitud={ac[-1]:.4f} | Error={er[-1]:.4f}")

# Guardar las gráficas junto al archivo, independientemente de dónde se ejecute.
directorio_figs = Path(__file__).resolve().parent / "figs"
directorio_figs.mkdir(parents=True, exist_ok=True)

# Exactitud y proporción de errores para cada dígito.
fig, ax = plt.subplots(figsize=(10, 5))
posiciones = np.arange(10)
ax.bar(posiciones - 0.2, ac, width=0.4, label="Exactitud")
ax.bar(posiciones + 0.2, er, width=0.4, label="Error")
ax.set(title="MNIST - Random Forest - Resultados por clase", xlabel="Dígito",
       ylabel="Proporción", xticks=posiciones, ylim=(0, 1))
ax.legend()
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_random_forest_exactitud_por_clase.png", dpi=150)

# Filas: clases reales. Columnas: clases predichas.
fig, ax = plt.subplots(figsize=(9, 8))
ConfusionMatrixDisplay.from_predictions(
    y_test, pr, labels=np.arange(10), cmap="Blues", ax=ax, colorbar=False
)
ax.set_title("MNIST - Random Forest - Matriz de confusión")
ax.set_xlabel("Dígito predicho")
ax.set_ylabel("Dígito real")
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_random_forest_matriz_confusion.png", dpi=150)

# Mostrar las imágenes originales del conjunto de prueba.
fig, axs = plt.subplots(2, 5, figsize=(10, 5))
for indice, ax in enumerate(axs.ravel()):
    ax.imshow(img_test[indice], cmap="gray")
    color = "green" if y_test[indice] == pr[indice] else "red"
    ax.set_title(f"Real: {y_test[indice]} / Pred: {pr[indice]}", color=color)
    ax.axis("off")
fig.suptitle("MNIST - Random Forest - Predicciones")
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_random_forest_predicciones.png", dpi=150)

# Mostrar hasta diez ejemplos que el modelo clasificó incorrectamente.
indices_error = np.flatnonzero(pr != y_test)[:10]
if len(indices_error):
    fig, axs = plt.subplots(2, 5, figsize=(10, 5))
    for ax in axs.ravel():
        ax.axis("off")
    for ax, indice in zip(axs.ravel(), indices_error):
        ax.imshow(img_test[indice], cmap="gray")
        ax.set_title(f"Real: {y_test[indice]} / Pred: {pr[indice]}", color="red")
    fig.suptitle("MNIST - Random Forest - Ejemplos mal clasificados")
    fig.tight_layout()
    fig.savefig(directorio_figs / "mnist_random_forest_mal_clasificados.png", dpi=150)

print(f"Gráficas guardadas en: {directorio_figs}")
plt.show()
