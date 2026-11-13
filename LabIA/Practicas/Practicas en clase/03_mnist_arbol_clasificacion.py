from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from sklearn.model_selection import train_test_split
RANDOM_STATE=42
N_MUESTRAS=12000
(a, b), (c, d)=mnist.load_data()
X=np.concatenate((a, c), axis=0)
y=np.concatenate((b, d), axis=0)
rng=np.random.default_rng(RANDOM_STATE)
indices=rng.choice(X.shape[0], size=N_MUESTRAS, replace=False)
X_img=X[indices]; y=y[indices]
X=X_img.reshape(len(X_img), -1).astype(np.float32) / 255.0
X_train, X_test, y_train, y_test=train_test_split(X, y, test_size=0.25, random_state=RANDOM_STATE)

from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, ConfusionMatrixDisplay
MAX_PROF=15
m=DecisionTreeClassifier(max_depth=MAX_PROF, random_state=RANDOM_STATE); m.fit(X_train, y_train)
pr=m.predict(X_test); ok=int(np.sum(pr==y_test)); bad=int(np.sum(pr!=y_test)); total=len(y_test); acc=accuracy_score(y_test, pr)
print(f"== Arbol de clasificacion (max_depth={MAX_PROF}) ==")
print(f"Total: {total} Ok: {ok} Bad: {bad} Accuracy: {acc:.4f}")
print("Hojas:", m.get_n_leaves(), "Profundidad:", m.get_depth())
print("Exactitud por clase:")
print("Mal clasificados (primeros 10):", np.where(pr!=y_test)[0][:10])
ac=[];er=[]
for d in range(10):
    ac.append(accuracy_score(y_test[y_test==d], pr[y_test==d]))
    er.append(1-ac[-1])
    print(f"Clase {d}: Accuracy: {ac[-1]:.4f} Error: {er[-1]:.4f}")

# Guardar las gráficas junto al archivo, independientemente de dónde se ejecute.
directorio_figs = Path(__file__).resolve().parent / "figs"
directorio_figs.mkdir(parents=True, exist_ok=True)

# Exactitud y proporción de errores para cada dígito.
fig, ax = plt.subplots(figsize=(10, 5))
posiciones = np.arange(10)
ax.bar(posiciones - 0.2, ac, width=0.4, label="Exactitud")
ax.bar(posiciones + 0.2, er, width=0.4, label="Error")
ax.set(title="MNIST - Resultados por clase", xlabel="Dígito",
       ylabel="Proporción", xticks=posiciones, ylim=(0, 1))
ax.legend()
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_exactitud_por_clase.png", dpi=150)

# Filas: clases reales. Columnas: clases predichas.
fig, ax = plt.subplots(figsize=(9, 8))
ConfusionMatrixDisplay.from_predictions(
    y_test, pr, labels=np.arange(10), cmap="Blues", ax=ax, colorbar=False
)
ax.set_title("MNIST - Matriz de confusión")
ax.set_xlabel("Dígito predicho")
ax.set_ylabel("Dígito real")
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_matriz_confusion.png", dpi=150)

# Recuperar las imágenes desde los datos normalizados de prueba.
imagenes_prueba = X_test.reshape(-1, 28, 28)
fig, axs = plt.subplots(2, 5, figsize=(10, 5))
for indice, ax in enumerate(axs.ravel()):
    ax.imshow(imagenes_prueba[indice], cmap="gray")
    color = "green" if y_test[indice] == pr[indice] else "red"
    ax.set_title(f"Real: {y_test[indice]} / Pred: {pr[indice]}", color=color)
    ax.axis("off")
fig.suptitle("MNIST - Predicciones")
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_predicciones.png", dpi=150)

# Mostrar hasta diez ejemplos que el modelo clasificó incorrectamente.
indices_error = np.flatnonzero(pr != y_test)[:10]
if len(indices_error):
    fig, axs = plt.subplots(2, 5, figsize=(10, 5))
    for ax in axs.ravel():
        ax.axis("off")
    for ax, indice in zip(axs.ravel(), indices_error):
        ax.imshow(imagenes_prueba[indice], cmap="gray")
        ax.set_title(f"Real: {y_test[indice]} / Pred: {pr[indice]}", color="red")
    fig.suptitle("MNIST - Ejemplos mal clasificados")
    fig.tight_layout()
    fig.savefig(directorio_figs / "mnist_mal_clasificados.png", dpi=150)

# Limitar la visualización a los primeros niveles para que sea legible.
fig, ax = plt.subplots(figsize=(20, 10))
plot_tree(m, max_depth=3, class_names=[str(d) for d in range(10)],
          filled=True, rounded=True, fontsize=8, ax=ax)
ax.set_title(f"MNIST - Árbol de clasificación (max_depth={MAX_PROF}, vista parcial)")
fig.tight_layout()
fig.savefig(directorio_figs / "mnist_arbol_clasificacion.png", dpi=150)

print(f"Gráficas guardadas en: {directorio_figs}")
plt.show()
