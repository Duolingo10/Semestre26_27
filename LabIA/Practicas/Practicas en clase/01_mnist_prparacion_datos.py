import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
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

print("Total:", len(X), "Entrenamiento:", len(X_train), "Prueba:", len(X_test))
fig, axs=plt.subplots(2, 5, figsize=(10, 5))
for i in range(10):
    indice=np.where(y_train==i)[0][0]
    ax=axs[i//5, i%5]
    ax.imshow(X_train[indice].reshape(28, 28), cmap='gray')
    ax.set_title(f"Dígito {i}")
    ax.axis('off')

plt.suptitle("MNIST - Ejemplos de entrenamiento")
plt.tight_layout()
directorio_figs=Path(__file__).resolve().parent / "figs"
directorio_figs.mkdir(parents=True, exist_ok=True)
plt.savefig(directorio_figs / "mnist_ejemplos.png", dpi=150)
plt.show()
#Total: 12000 Entrenamiento: 9000 Prueba: 3000
