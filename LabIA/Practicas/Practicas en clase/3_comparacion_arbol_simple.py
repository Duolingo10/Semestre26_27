from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

RNG_SEED = 42

data = load_wine()
X, y = data.data, data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=RNG_SEED, stratify=y
)

tree = DecisionTreeClassifier(random_state=RNG_SEED)
tree.fit(X_train, y_train)
y_pred_tree = tree.predict(X_test)
acc_tree = accuracy_score(y_test, y_pred_tree)

rf = RandomForestClassifier(n_estimators=50, random_state=RNG_SEED, n_jobs=-1)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
acc_rf = accuracy_score(y_test, y_pred_rf)

print("== Comparación de modelos ==")
print(f"Árbol de decisión simple - Accuracy test: {acc_tree:.4f}")
print(f"Random Forest            - Accuracy test: {acc_rf:.4f}")
print("\nMejora absoluta:", round(acc_rf - acc_tree, 4))