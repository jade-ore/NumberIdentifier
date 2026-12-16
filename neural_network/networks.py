from neural_network.neurons import Neuron
from neural_network.layers import Layer

class Network:
    layers = []
    results = []

    def __init__(self, layer_sizes, weights=[]):

        # generate layers 
        for i in layer_sizes:
            layer = Layer(i)
            self.layers.append(layer)

        for index, layer in enumerate(self.layers):

            # set prev and next layers
            if index == 0:
                layer.next_layer = self.layers[index + 1]
            elif index == len(self.layers) - 1:
                layer.prev_layer = self.layers[index - 1]
                layer.generate_weights()
            else:
                layer.next_layer = self.layers[index + 1]
                layer.prev_layer = self.layers[index - 1]
                layer.generate_weights()

        if len(weights) > 0:
            for i, layer in enumerate(self.layers):
                layer.set_weights(weights[i])

    def feed_foward(self, input=[]):
        output = self.layers[0].feed_foward(input)
        return output

    def train(self, examples, epoch_size):
        training_steps = 0
        average_cost = 0
        for e in examples:
            output = self.feed_foward(e[0])
            cost = 0
            for i in range(len(output)):
                cost += (output[i] - e[1][i]) ** 2
                average_cost += cost
            self.backprop(e[1])
            training_steps += 1
            if training_steps == epoch_size:
                print(f"average cost over {training_steps} examples: {average_cost / training_steps}")
                training_steps = 0
                average_cost = 0

    def backprop(self, target):
        self.layers[-1].backprop(target)