from neural_network.neurons import Neuron
import random

class Layer:
    
    def __init__(self, num_neurons):
        self.size = num_neurons
        self.neurons = []
        for i in range(num_neurons):
            self.neurons.append(Neuron(random.random() * random.choice([1, -1])))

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
                value = self.neurons[i].sigmoid(input=val)
                output.append(value)
                self.neurons[i].value = value

        if self.next_layer:
            return self.next_layer.feed_foward(output)
        else:
            return output

    def set_weights(self, weights):
        for i, neuron in enumerate(self.neurons):
            neuron.set_weights(weights[i])

    def backprop(self, target):
        if not self.prev_layer:
            return
        for i, neuron in enumerate(self.neurons):
            # find derivateive of self to cost
            if not self.next_layer:
                self.neurons_to_cost.append(2 * (neuron.value - target[i]))
            else:
                sum_of_derivatives = 0
                for j in range(len(self.next_layer.neurons)):
                    sum_of_derivatives += self.next_layer.neurons_to_cost[j] * self.next_layer.neurons[j].value * self.next_layer.neurons[j].prev_weights[i]
                    self.next_layer.neurons[j].change_prev_weights()
                sum_of_derivatives /= len(self.next_layer.neurons)
                self.neurons_to_cost.append(sum_of_derivatives)

            # make each neuron update its own values
            neuron.update_values(self.neurons_to_cost[i], self.prev_layer.neurons) 

        # next layer
        self.prev_layer.backprop(target)

        self.neurons_to_cost = []

    def __repr__(self):
        return f"Layer with size {len(self.neurons)}"