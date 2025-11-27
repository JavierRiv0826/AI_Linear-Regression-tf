#✅1. Import libraries
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt


#✅ 2. Create synthetic dataset

# Generate 200 random x values
X = np.linspace(-5, 5, 200).reshape(-1, 1)

# True relationship: y = 3x + 2 + noise
y = 3 * X + 2 + np.random.randn(200, 1) * 0.5

#visualization
plt.scatter(X, y)
plt.show()


#✅ 3. Build Logistic Regression model
#Linear regression is simply a dense layer with no activation
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1)
])


#✅ 4. Compile the model
model.compile(
    optimizer='adam',
    loss='mse'
)


#✅ 5. Train the model
history = model.fit(X, y, epochs=800, verbose=1)
#More epochs → closer fit to the true line


#✅ 6. Test prediction
sample = np.array([[2.0]])  # predict y when x = 2
prediction = model.predict(sample)

print("Predicted y for x=2:", prediction[0][0])


#✅ 7. Check learned weights (optional but educational!)

# Get learned parameters
weights, bias = model.layers[0].get_weights()
print("Weights:", weights)
print("Bias:", bias)
#Expected values: Weight ≈ 3 & Bias ≈ 2

# Compute predicted line
y_pred_line = model.predict(X)


#✅ Extra: Visualizing the decision boundary
# Plot
plt.scatter(X, y, label="Data")
plt.plot(X, y_pred_line, color='red', label="Fitted line", linewidth=2)
plt.legend()
plt.show()
