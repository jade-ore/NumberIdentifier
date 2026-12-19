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
        self.value = self.sigmoid(self.value)
        return self.value

    def update_values(self, self_to_cost, prev_neurons):
        bias_change = self_to_cost * self.value * (1 - self.value)
        self.bias -= bias_change 

        for i, neuron in enumerate(prev_neurons):
            self.weights[i] -= bias_change * neuron.value 

    def sigmoid(self, input):
        return 1 / (1 + math.exp(-1 * input))
    
    def set_weights(self, weights):
        self.weights = weights

    def generate_weights(self, num):
        for i in range(num):
            self.weights.append(random.random() * random.choice([-1, 1]))
        self.prev_weights = self.weights.copy() 

    def set_bias(self, bias):
        self.bias = bias

    def set_prev_neurons(self, prev_neurons):
        self.prev_neurons = prev_neurons

    def __repr__(self):
        return f"Neuron(b: {self.bias} w: {self.weights})"



