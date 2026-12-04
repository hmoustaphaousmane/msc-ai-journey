# Implementation of Artificial Neural Network (ANN)

# 1. Import required libraries
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# 2. Load the dataset (breast cancer)
data = load_breast_cancer()
X = data.data
y = data.target

#  3. Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 4. Normalize the features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.fit_transform(X_test)

# 5. Create an ANN model
ann = MLPClassifier(hidden_layer_sizes=(20, 10), max_iter=500)

# 6. Train the model
ann.fit(X_train, y_train)

# 7. Predict test data
y_pred = ann.predict(X_test)

# 8. Calculate accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))
