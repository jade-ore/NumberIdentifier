import math
import random

class Network:
    layers = []
    results = []

    def __init__(self, *args):

        # generate neurons 
        for i in args:
            layer = []
            for j in range(i):
                layer.append(Neuron())
            self.layers.append(layer.copy()) 

        # generate weights
        for index, layer in enumerate(self.layers):
            if index != len(self.layers) - 1:
                neuron.num_neurons_next = args[index + 1]
            if index == 0:
                continue
            prev_neurons = self.layers[index - 1]
            for neuron in layer:
                neuron.set_prev_neurons(prev_neurons)
                weights = []
                for i in range(len(prev_neurons)):
                    weights.append(random.random())
                neuron.set_weights(weights)

    def feed_foward(self, input=[]):
        first_layer = False 
        for layer in self.layers:
            if first_layer:
                for index, neuron in enumerate(self.layers):
                    neuron.get_value(input[index])
                first_layer = not first_layer
                continue
            for neuron in layer:
                neuron.get_value()

        for neuron in self.layers[-1]:
            self.results.append(neuron.value)

        print(self.results)
        return self.results

    def train(self):
       examples = generateTrainingExamples(15)
       for e in examples:
           result = self.feed_foward(e[0]) 
           cost = result - e[1]
           self.backprop(cost)

    def backprop(self, cost):
        for layer in reversed(self.layers):
            for neuron in layer:
                neuron.update_values() 

def generateTrainingExamples(number):
    examples = []
    for i in range(number):
        cool_number = round(random.random())
        example = [cool_number, int(not cool_number)]
        examples.append(example)

    return examples


class Neuron:
    bias = 0
    value = 0
    prev_neurons = []
    weights = []
    num_neurons_next = 0
    def __init__(self, bias=0):
        self.bias = bias

    def get_value(self, input=0):
        if len(self.prev_neurons) == 0:
            self.value = self.sigmoid(input) 
            return self.value 

        for index, neuron in enumerate(self.prev_neurons):
            self.value += neuron.value * self.weights[index]
        self.value += self.bias
        self.value = self.sigmoid(self.value)

        return self.value

    def update_values(self, cost, value):
        bias_update = 2 * cost * self.value * (1 - self.value)
        self.bias -= bias_update # negative gradient

        for i, weight in enumerate(self.weights):
            weight_update = bias_update * self.prev_neurons[i].value
            weight -= weight_update

        self_cost = cost
        if self.num_neurons_next > 0:
            self_cost = 0
        for neuron in self.prev_neurons:
            neuron.update_values(self_cost, self.value)

    def sigmoid(self, input):
        return 1 / (1 + math.exp(-1 * input))
    
    def set_weights(self, weights):
        self.weights = weights

    def set_bias(self, bias):
        self.bias = bias

    def set_prev_neurons(self, prev_neurons):
        self.prev_neurons = prev_neurons

    def __repr__(self):
        return f"Neuron(b: {self.bias} w: {self.weights})"


    
cool = Network(1, 3, 1)

cool.feed_foward(0.5)