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
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

prof = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, None]
accs = []
errs = []

for p in prof:
    m = DecisionTreeClassifier(max_depth=p, random_state=RANDOM_STATE)
    m.fit(X_train, y_train)
    pr = m.predict(X_test)
    ok = int(np.sum(pr == y_test))
    bad = int(np.sum(pr != y_test))
    acc = accuracy_score(y_test, pr)
    accs.append(acc)
    errs.append(bad)
    print(f"== Árbol de clasificación (max_depth={p}) ==")
    print(f"Total: {len(y_test)} Ok: {ok} Bad: {bad} Accuracy: {acc:.4f}")
    print("Hojas:", m.get_n_leaves(), "Profundidad:", m.get_depth())
    print("Exactitud por clase:")
    for digito in range(10):
        mascara = y_test == digito
        exactitud = accuracy_score(y_test[mascara], pr[mascara])
        print(f"Clase {digito}: Accuracy: {exactitud:.4f}")

k = int(np.argmax(accs))
print("Mejor profundidad:", prof[k])
print("Mejor exactitud:", round(accs[k], 4))
print("Errores:", errs[k])

lab = ['Sin límite' if p is None else str(p) for p in prof]
directorio_figs = Path(__file__).resolve().parent / 'figs'
directorio_figs.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(9, 5))
plt.plot(lab, accs, marker='o')
plt.xlabel('Profundidad máxima')
plt.ylabel('Exactitud')
plt.title('MNIST - Exactitud vs profundidad')
plt.tight_layout()
ruta_exactitud = directorio_figs / 'mnist_seleccion_profundidad_exactitud.png'
plt.savefig(ruta_exactitud, dpi=150)

plt.figure(figsize=(9, 5))
plt.plot(lab, errs, marker='o')
plt.xlabel('Profundidad máxima')
plt.ylabel('Mal clasificados')
plt.title('MNIST - Errores vs profundidad')
plt.tight_layout()
ruta_errores = directorio_figs / 'mnist_seleccion_profundidad_errores.png'
plt.savefig(ruta_errores, dpi=150)

print(f"Gráfica de exactitud guardada en: {ruta_exactitud}")
print(f"Gráfica de errores guardada en: {ruta_errores}")
plt.show()
