# Random Forest con diferentes números de árboles
# Dataset Wine de scikit-learn
# Compara la exactitud en entrenamiento y prueba.
# Guarda la figura en figs/accuracy_vs_estimators.png.

from pathlib import Path

import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

RNG_SEED = 42
OUT_DIR = Path("figs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

data = load_wine()
X, y = data.data, data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=RNG_SEED, stratify=y
)

n_list = [5, 10, 20, 50, 100, 200]
acc_train, acc_test = [], []

print("== Random Forest con diferentes números de árboles ==")
for n in n_list:
    clf = RandomForestClassifier(n_estimators=n, random_state=RNG_SEED, n_jobs=-1)
    clf.fit(X_train, y_train)

    ytr = clf.predict(X_train)
    yte = clf.predict(X_test)
    acc_train.append(accuracy_score(y_train, ytr))
    acc_test.append(accuracy_score(y_test, yte))
    print(f"Árboles: {n:3d} | Entrenamiento: {acc_train[-1]:.4f} | Prueba: {acc_test[-1]:.4f}")

fig, ax = plt.subplots()
ax.plot(n_list, acc_train, "o-", label="Entrenamiento")
ax.plot(n_list, acc_test, "s-", label="Prueba")
ax.set(
    title="Random Forest en el dataset Wine",
    xlabel="Número de árboles",
    ylabel="Exactitud",
)
ax.set_xticks(n_list)
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
output_path = OUT_DIR / "accuracy_vs_estimators.png"
fig.savefig(output_path, dpi=150)
plt.close(fig)
print(f"Gráfica guardada en {output_path}")
