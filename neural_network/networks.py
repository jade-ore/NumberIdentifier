from neural_network.neurons import Neuron
from neural_network.layers import Layer
import ast

class Network:

    def __init__(self, layer_sizes, weights=[]):

        self.layers = []
        self.results = []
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

    def import_weights(self, filepath="weights.w"):
        with open(filepath, "r") as file:
            array = ast.literal_eval(file.read())
            print(array[0])
            print(self.layers)
            for i, layer in enumerate(self.layers):
                layer.set_weights(array[i])

    def import_bias(self, filepath="bias.b"):
        with open(filepath, "r") as file:
            array = ast.literal_eval(file.read())
            for i, layer in enumerate(self.layers):
                layer.set_bias(array[i])

    def export_weights(self, filepath="weights.w"):
        total_weights = []
        for layer in self.layers:
            total_weights.append(layer.export_weights())

        with open(filepath, "w") as file:
            file.write(str(total_weights))
            file.close()
    
    def export_bias(self, filepath="bias.b"):
        total_bias = []
        for layer in self.layers:
            total_bias.append(layer.export_bias())

        with open(filepath, "w") as file:
            file.write(str(total_bias))
            file.close()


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