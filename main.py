import math

class Network:
    layers = []
    def __init__(self, *args):

        print("initialize network")
        # generate neurons 
        for i in args:
            layer = []
            for j in range(i):
                layer.append(Neuron())
            self.layers.append(layer.copy()) 

        current_weight = 0
        wats = [1.5, 2, 3, 0.2]
        # generate weights
        for index, layer in enumerate(self.layers):
            if index == 0:
                continue
            prev_neurons = self.layers[index - 1]
            for neuron in layer:
                neuron.set_prev_neurons(prev_neurons)
                weights = []
                for i in range(len(prev_neurons)):
                    weights.append(wats[current_weight])
                    current_weight +=1 
                neuron.set_weights(weights)

        print(self.layers)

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

        print(self.layers[-1][0].value)


class Neuron:
    bias = 0
    value = 0
    prev_neurons = []
    weights = []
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

    
cool = Network(1, 2, 1)

cool.feed_foward(0.5)