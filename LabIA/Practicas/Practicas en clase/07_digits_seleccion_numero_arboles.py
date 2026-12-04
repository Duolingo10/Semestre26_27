import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
datos = load_digits()
X = datos.data
y = datos.target
X_img = datos.images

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
plt.title("DIGITS - Exactitud según el número de árboles")
plt.tight_layout()
plt.savefig("07_digits_seleccion_numero_arboles_exactitud.png", dpi=150)

plt.figure(figsize=(9, 5))
plt.plot(valores_n, errores, marker="o")
plt.xlabel("Número de árboles")
plt.ylabel("Número de pruebas mal clasificadas")
plt.title("DIGITS - Errores según el número de árboles")
plt.tight_layout()
plt.savefig("07_digits_seleccion_numero_arboles_errores.png", dpi=150)
plt.show()
