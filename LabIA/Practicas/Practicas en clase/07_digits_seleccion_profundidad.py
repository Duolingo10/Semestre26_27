import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

RANDOM_STATE = 42

# Cargar los dígitos y separar entrenamiento y prueba.
datos = load_digits()
X = datos.data
y = datos.target
X_img = datos.images
X_train, X_test, y_train, y_test, img_train, img_test = train_test_split(
    X, y, X_img, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)

# Evaluar las profundidades indicadas en el ejemplo de clase.
prof = [2, 4, 6, 8, 10, 12, 15, 20, None]
accs = []
errs = []

for p in prof:
    m = DecisionTreeClassifier(max_depth=p, random_state=RANDOM_STATE)
    m.fit(X_train, y_train)
    pr = m.predict(X_test)
    acc = accuracy_score(y_test, pr)
    er = int(np.sum(pr != y_test))
    accs.append(acc)
    errs.append(er)
    print(f"max_depth={p}: Exactitud={acc:.4f}, Mal clasificados={er}")

k = int(np.argmax(accs))
print("Mejor profundidad:", prof[k])
print("Mejor exactitud:", round(accs[k], 4))
print("Errores:", errs[k])

lab = ['Sin límite' if p is None else str(p) for p in prof]
directorio_figs = Path(__file__).resolve().parent / 'figs'
directorio_figs.mkdir(parents=True, exist_ok=True)

# Gráfica de exactitud frente a profundidad.
plt.figure(figsize=(9, 5))
plt.plot(lab, accs, marker='o')
plt.xlabel('Profundidad máxima')
plt.ylabel('Exactitud')
plt.title('DIGITS - Exactitud vs profundidad')
plt.tight_layout()
ruta_exactitud = directorio_figs / '07_digits_seleccion_profundidad_exactitud.png'
plt.savefig(ruta_exactitud, dpi=150)

# Gráfica de errores frente a profundidad.
plt.figure(figsize=(9, 5))
plt.plot(lab, errs, marker='o')
plt.xlabel('Profundidad máxima')
plt.ylabel('Mal clasificados')
plt.title('DIGITS - Errores vs profundidad')
plt.tight_layout()
ruta_errores = directorio_figs / '07_digits_seleccion_profundidad_errores.png'
plt.savefig(ruta_errores, dpi=150)

print(f"Gráfica de exactitud guardada en: {ruta_exactitud}")
print(f"Gráfica de errores guardada en: {ruta_errores}")
plt.show()
