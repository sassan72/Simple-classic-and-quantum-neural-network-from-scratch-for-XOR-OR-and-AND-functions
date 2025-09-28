import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
np.random.seed(42)

class ANDNeuralNetwork:

	def __init__(self, learning_rate = 0.1):

		self.w1 = np.random.randn(2, 2) # a Gaussian distribution for the weights. it is a two by two matrix
		self.b1 = np.random.randn(1, 2) # bias hidden layer

		self.w2 = np.random.randn(2, 1) # a Gaussian dist for weights between hidden neurons and output neuron.
		self.b2 = np.random.randn(1, 1) # output bias layer
		self.lr = learning_rate

	def sigmoid(self, x):

		return 1/(1 + np.exp(-x))

	def sigmoid_derivative(self, x):

		return self.sigmoid(x) * (1 - self.sigmoid(x))

	def forward_net(self, x):

		self.z1 = np.dot(x, self.w1) + self.b1

		self.a1 = self.sigmoid(self.z1)

		self.z2 = np.dot(self.a1, self.w2) + self.b2

		self.a2 = self.sigmoid(self.z2)

		return self.a2

	def backward_func(self, x, y, output):

		n = x.shape[0]

		dZ2 = output - y
		dW2 = (1/n) * np.dot(self.a1.T, dZ2)
		db2 = (1/n) * np.sum(dZ2, axis = 0, keepdims = True)

		dA1 = np.dot(dZ2, self.w2.T)
		dZ1 = dA1 * self.sigmoid_derivative(self.a1)
		dW1 = (1/n) * np.dot(X.T, dZ1)
		db1 = (1/n) * np.sum(dZ1, axis=0, keepdims=True)
		self.w2 -= self.lr * dW2
		self.b2 -= self.lr * db2
		self.w1 -= self.lr * dW1
		self.b1 -= self.lr * db1


	def training(self, x, y, epochs):

		losses = []


		for epoch in range(epochs):

			output = self.forward_net(x)

			loss = np.mean((output - y)**2)
			losses.append(loss)

			self.backward_func(x, y, output)

			if epoch % 100 == 0:
				print(f"Epoch {epoch}, Loss: {loss:.6f}")

		return losses

	def predict(self, X):

		output = self.forward_net(X)

		return (output > 0.5).astype(int)



# XOR dataset
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [0], [0], [1]])



nn = ANDNeuralNetwork(learning_rate = 1)

losses = nn.training(X, y, 10000)

predictions = nn.predict(X)
print("\nXOR Predictions:")
for i in range(len(X)):
    print(f"Input: {X[i]}, Expected: {y[i][0]}, Predicted: {predictions[i][0]}")

accuracy = accuracy_score(y, predictions)
print(f"\nAccuracy: {accuracy * 100:.2f}%")

# Plot training loss
plt.figure(figsize=(10, 6))
plt.plot(losses)
plt.title('Training Loss for XOR Neural Network')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.yscale('log')
plt.grid(True)
plt.show()








