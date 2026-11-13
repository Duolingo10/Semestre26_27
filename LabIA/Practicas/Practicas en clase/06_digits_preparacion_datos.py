import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
RANDOM_STATE=42
datos=load_digits()
X=datos.data; y=datos.target; X_img=datos.images
X_train, X_test, y_train, y_test=train_test_split(X, y, test_size=0.25, random_state=RANDOM_STATE)
X_img_train=X_train.reshape(-1, 8, 8)
print("Total:", len(X), "Entrenamiento:", len(X_train), "Prueba:", len(X_test))
fig, axs=plt.subplots(2, 5, figsize=(10, 5))
for digito, ax in enumerate(axs.ravel()):
    indice=np.where(y_train==digito)[0][0]
    ax.imshow(X_img_train[indice], cmap='gray')
    ax.set_title(f"Dígito {digito}")
    ax.axis('off')
fig.suptitle("Dígitos - Ejemplos de entrenamiento")
fig.tight_layout()
directorio_figs=Path(__file__).resolve().parent / "figs"
directorio_figs.mkdir(parents=True, exist_ok=True)
ruta=directorio_figs / "digitos_ejemplos.png"
fig.savefig(ruta, dpi=150)
print(f"Gráfica guardada en: {ruta}")
plt.show()
