import math
import random

class Neuron:
    bias = 0
    value = 0
    weights = []

    def __init__(self, bias=0):
        self.bias = bias

    def get_value(self, input=[]):
        value = 0
        for i, value in enumerate(input):
            self.value += value * self.weights[i]
        self.value = self.sigmoid(self.value)
        return self.value

    def update_values(self, cost, partial_prev_to_cost, num_ahead_neurons):
       
        bias_update = partial_prev_to_cost * cost * self.value * (1 - self.value)
        self.bias -= bias_update # negative gradient

        for i, weight in enumerate(self.weights):
            weight_update = bias_update * self.prev_neurons[i].value
            weight -= weight_update

        return

    def sigmoid(self, input):
        return 1 / (1 + math.exp(-1 * input))
    
    def set_weights(self, weights):
        self.weights = weights

    def generate_weights(self, num):
        for i in range(num):
            self.weights.append(random.random())

    def set_bias(self, bias):
        self.bias = bias

    def set_prev_neurons(self, prev_neurons):
        self.prev_neurons = prev_neurons

    def __repr__(self):
        return f"Neuron(b: {self.bias} w: {self.weights})"



