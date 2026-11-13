import os
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from pathlib import Path

RNG_SEED=42
OUT_DIR=Path("figs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

#Datos
data=load_wine()
X, y=data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(X,  y, test_size=0.25, random_state=RNG_SEED, stratify=y)
depths=list(range(1, 21))+[None] #None = sin limite(arbol completo)
train_acc=[]
test_acc=[]

print("==Arboles con diferentes profundidades==")
for d in depths:
    clf=DecisionTreeClassifier(max_depth=d, random_state=RNG_SEED)
    clf.fit(X_train, y_train)
    ytr=clf.predict(X_train)
    yte=clf.predict(X_test)
    a_tr=accuracy_score(y_train, ytr)
    a_te=accuracy_score(y_test, yte)
    train_acc.append(a_tr)
    test_acc.append(a_te)
    label_d="None" if d is None else str(d)
    print(f"Profundidad= {label_d:>4} | Accuracy Train= {a_tr:.3f} | Accuracy Test= {a_te:.3f}")

#   Graficar resultados
x=[d if d is not None else (max([dd for dd in depths if dd is not None])+1) for d in depths] #None se grafica como 21
ticklabels=[str(d) if d is not None else "None" for d in depths]

plt.figure()
plt.plot(x, train_acc, label="Train", marker='o')
plt.plot(x, test_acc, label="Test", marker='o')
plt.xticks(x, ticklabels)
plt.xlabel("Profundidad del árbol")
plt.ylabel("Accuracy")
plt.title("Accuracy vs Profundidad del árbol(WINE)")
plt.legend()
plt.tight_layout()
plt.savefig(OUT_DIR/"accuracy_vs_depth.png", dpi=300)
print(f"Figura guardada en: {OUT_DIR/'accuracy_vs_depth.png'}")    
