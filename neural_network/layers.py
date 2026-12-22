from neural_network.neurons import Neuron
import random
import math

class Layer:
    
    def __init__(self, num_neurons):
        self.size = num_neurons
        self.neurons = []
        for i in range(num_neurons):
            self.neurons.append(Neuron(0))

        self.next_layer = None
        self.prev_layer = None
        self.neurons_to_cost = []
         
    def generate_weights(self):
        num_weights = self.prev_layer.size
        for neuron in self.neurons:
            neuron.generate_weights(num_weights)

    def export_weights(self):
        weights = []
        for neuron in self.neurons:
            weights.append(neuron.export_weights())
        return weights

    def export_bias(self):
        bias = []
        for neuron in self.neurons:
            bias.append(neuron.bias)
        return bias

    def set_bias(self, biases):
        for i in range(len(self.neurons)):
            self.neurons[i].bias = biases[i]

    def feed_foward(self, input):
        output = []
        if self.prev_layer:
           for neuron in self.neurons:
               output.append(neuron.get_value(input))
        else:
            for i, val in enumerate(input):
                value = self.neurons[i].ReLU(input=val)
                output.append(value)
                self.neurons[i].value = value
                

        if self.next_layer:
            return self.next_layer.feed_foward(output)
        else:
            return self.softmax(output)

    def softmax(self, input):
        sum = 0
        out = input.copy()
        for i in input:
            sum += math.exp(i)

        for i, val in enumerate(input):
            out[i] = math.exp(val) / sum 
        return out

    def set_weights(self, weights):
        for i, neuron in enumerate(self.neurons):
            neuron.set_weights(weights[i])

    def backprop(self, target):
        
        if not self.prev_layer:
            return
        for i, neuron in enumerate(self.neurons):
            # find derivateive of self to cost
            if not self.next_layer:
                self.neurons_to_cost.append(neuron.value - target[i])
                neuron.update_values(self.neurons_to_cost[i], self.prev_layer.neurons, True) 
            else:
                sum_of_derivatives = 0
                for j, next_neuron in enumerate(self.next_layer.neurons):
                    # not self.nextlayer.nextlayer ensures it will always be on if it is the second to last layer because softmax is used instead of relu
                    sum_of_derivatives += self.next_layer.neurons_to_cost[j] * int((neuron.value > 0) or (not self.next_layer.next_layer)) * next_neuron.prev_weights[i]
                    next_neuron.change_prev_weights()
                sum_of_derivatives /= len(self.next_layer.neurons)
                self.neurons_to_cost.append(sum_of_derivatives)
                neuron.update_values(self.neurons_to_cost[i], self.prev_layer.neurons, False)


        # next layer
        self.prev_layer.backprop(target)

        self.neurons_to_cost = []

    def __repr__(self):
        return f"Layer with size {len(self.neurons)}"