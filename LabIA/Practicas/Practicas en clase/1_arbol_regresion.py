import warnings
warnings.filterwarnings("ignore")
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

RNG_SEED=42

print("Cargando dataset California Housing...")
try:
    data=fetch_california_housing(as_frame=True)
except Exception as e:
    print("[ERROR] No se puede descargar el dataset:", e)
    raise SystemExit(1)
X, y=data.data, data.target
X_train, X_test, y_train, y_test=train_test_split(X, y, test_size=0.25, random_state=RNG_SEED)

reg=DecisionTreeRegressor(random_state=RNG_SEED)
reg.fit(X_train, y_train)

print("== Arbol de regresion (por defecto) ==")
print("R^2 train:", round(reg.score(X_train, y_train), 4)) #1.0
print("R^2 test:", round(reg.score(X_test, y_test), 4)) #0.6-0.7