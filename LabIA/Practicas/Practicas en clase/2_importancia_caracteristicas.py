from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

RNG_SEED = 42
OUT_DIR = Path("figs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

data = load_wine()
X, y = data.data, data.target
feature_names = data.feature_names

X_train, _, y_train, _ = train_test_split(
    X, y, test_size=0.25, random_state=RNG_SEED, stratify=y
)

clf = RandomForestClassifier(n_estimators=20, random_state=RNG_SEED, n_jobs=-1)
clf.fit(X_train, y_train)

importances = clf.feature_importances_
idx = np.argsort(importances)[::-1]
positions = np.arange(len(importances))

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(positions, importances[idx])
ax.set_xticks(positions, [feature_names[i] for i in idx], rotation=60, ha="right")
ax.set_ylabel("Importancia")
ax.set_title("Random Forest - Importancia de características (Wine)")
fig.tight_layout()

output_path = OUT_DIR / "importancia_caracteristicas.png"
fig.savefig(output_path, dpi=150)
plt.close(fig)
print(f"Gráfica guardada en {output_path}")
