import math
import random

class Neuron:

    def change_prev_weights(self):
        self.prev_weights = self.weights.copy()
    
    def __init__(self, bias):
        self.bias = bias
        self.value = 0
        self.weights = []
        self.prev_weights = []

    def export_weights(self):
        return self.weights

    def get_value(self, input=[]):
        self.value = 0
        for i, value in enumerate(input):
            self.value += value * self.weights[i]
        self.value += self.bias
        self.value = self.ReLU(self.value)
        return self.value

    def ReLU(self, input):
        if input > 0:
            return input
        else:
            return 0

    slowdown = 0.01

    def update_values(self, self_to_cost, prev_neurons, is_softmax):
        bias_change = self_to_cost * int((self.value > 0) or (is_softmax)) * self.slowdown
        self.bias -= bias_change
        for i, neuron in enumerate(prev_neurons):
            self.weights[i] -= bias_change * neuron.value 

    def sigmoid(self, input):
        return 1 / (1 + math.exp(-1 * input))

    def sigmoid_derivative(self):
        return self.value * (1 - self.value)
    
    def set_weights(self, weights):
        self.weights = weights

    kaiming_dist_constant = math.sqrt((2.0 / 784.0))
    half_kdc = kaiming_dist_constant / 2.0
    sixth_kdc = kaiming_dist_constant / 6.0

    def generate_weights(self, num):
        for i in range(num):
            self.weights.append(random.gauss(0, self.kaiming_dist_constant))
        self.prev_weights = self.weights.copy() 

    def __repr__(self):
        return f"Neuron(b: {self.bias} w: {self.weights})"



