# Implementation of Decision Tree Classifier

# Import required libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Create a Decision Tress classifier
model = DecisionTreeClassifier(random_state=42)

# Train the model using training data
model.fit(X_train, y_train)

# Predict the test data
y_pred = model.predict(X_test)

# Calculate the accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

# Display the decision tree
plt.figure(figsize=(10, 6))
plot_tree(
    model, filled=True,
    feature_names = iris.feature_names,
    class_names=iris.target_names
)
plt.show()
