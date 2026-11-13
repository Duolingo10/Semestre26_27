from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

RANDOM_STATE = 42
datos = load_digits()
X = datos.data
y = datos.target
X_img = datos.images
X_train, X_test, y_train, y_test, img_train, img_test = train_test_split(
    X, y, X_img, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)

MAX_DEPTH = 10
m = DecisionTreeClassifier(max_depth=MAX_DEPTH, random_state=RANDOM_STATE)
m.fit(X_train, y_train)
pr = m.predict(X_test)
ok = int(np.sum(pr == y_test))
bad = int(np.sum(pr != y_test))
total = len(y_test)

print("Profundidad máxima:", MAX_DEPTH)
print("Profundidad alcanzada:", m.get_depth())
print("Hojas:", m.get_n_leaves())
print("Exactitud:", round(accuracy_score(y_test, pr), 4))
print("Correctamente clasificados:", ok)
print("Mal clasificados:", bad)
print("Total de prueba:", total)
print("Porcentaje de error:", round(100 * bad / total, 2), "%")

# Contar aciertos y errores según el dígito real.
ac = []
er = []
for d in range(10):
    q = y_test == d
    ac.append(int(np.sum(pr[q] == d)))
    er.append(int(np.sum(pr[q] != d)))

x = np.arange(10)
plt.figure(figsize=(9, 5))
plt.bar(x, ac, label='Correctos')
plt.bar(x, er, bottom=ac, label='Incorrectos')
plt.xticks(x)
plt.xlabel('Dígito real')
plt.ylabel('Pruebas')
plt.title('DIGITS - Aciertos y errores')
plt.legend()
plt.tight_layout()

directorio_figs = Path(__file__).resolve().parent / 'figs'
directorio_figs.mkdir(parents=True, exist_ok=True)
ruta = directorio_figs / '08_digits_arbol_clasificacion_aciertos_errores.png'
plt.savefig(ruta, dpi=150)
print(f"Gráfica guardada en: {ruta}")
plt.show()
