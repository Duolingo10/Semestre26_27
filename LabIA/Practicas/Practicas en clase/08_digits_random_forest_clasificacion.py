from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

RANDOM_STATE = 42
datos = load_digits()
X = datos.data
y = datos.target
X_img = datos.images
X_train, X_test, y_train, y_test, img_train, img_test = train_test_split(
    X, y, X_img, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)

# Usar el mejor número de árboles obtenido en la práctica 07.
N_ESTIMATORS = 300
modelo = RandomForestClassifier(
    n_estimators=N_ESTIMATORS,
    random_state=RANDOM_STATE,
    n_jobs=-1,
)
modelo.fit(X_train, y_train)
pred = modelo.predict(X_test)

correctos = int(np.sum(pred == y_test))
incorrectos = int(np.sum(pred != y_test))
total = len(y_test)

print("Número de árboles:", N_ESTIMATORS)
print("Exactitud:", round(accuracy_score(y_test, pred), 4))
print("Correctamente clasificados:", correctos)
print("Mal clasificados:", incorrectos)
print("Total de prueba:", total)
print("Porcentaje de error:", round(100 * incorrectos / total, 2), "%")

# Contar aciertos y errores según el dígito real.
aciertos_por_digito = []
errores_por_digito = []
for digito in range(10):
    mascara = y_test == digito
    aciertos_por_digito.append(int(np.sum(pred[mascara] == digito)))
    errores_por_digito.append(int(np.sum(pred[mascara] != digito)))

x = np.arange(10)
plt.figure(figsize=(9, 5))
plt.bar(x, aciertos_por_digito, label='Correctos')
plt.bar(x, errores_por_digito, bottom=aciertos_por_digito, label='Incorrectos')
plt.xticks(x)
plt.xlabel('Dígito real')
plt.ylabel('Pruebas')
plt.title('DIGITS - Random Forest - Aciertos y errores')
plt.legend()
plt.tight_layout()

directorio_figs = Path(__file__).resolve().parent / 'figs'
directorio_figs.mkdir(parents=True, exist_ok=True)
ruta = directorio_figs / '08_digits_random_forest_clasificacion_aciertos_errores.png'
plt.savefig(ruta, dpi=150)
print(f"Gráfica guardada en: {ruta}")
plt.show()
