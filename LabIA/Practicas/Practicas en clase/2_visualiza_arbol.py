import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from pathlib import Path

RNG_SEED=42
MAX_DEPTH=3
OUT_DIR=Path("figs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

data=load_wine()
X, y=data.data, data.target
features_names=data.feature_names
class_names=[str(c) for c in data.target_names]

X_train, X_test, y_train, y_test = train_test_split(X,  y, test_size=0.25, random_state=RNG_SEED, stratify=y)
    
clf=DecisionTreeClassifier(max_depth=MAX_DEPTH, random_state=RNG_SEED)
clf.fit(X_train, y_train)

plt.figure(figsize=(12,8))
plot_tree(clf, feature_names=features_names, class_names=class_names, filled=True)
plt.title(f"Árbol de decisión (Profundidad={MAX_DEPTH})")
plt.tight_layout()
plt.savefig(OUT_DIR/f"arbol_decision_depth_{MAX_DEPTH}.png", dpi=300)
print(f"Figura guardada en: {OUT_DIR/f'arbol_decision_depth_{MAX_DEPTH}.png'}")