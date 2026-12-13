from neurons import Neuron
from layers import Layer

class Network:
    layers = []
    results = []

    def __init__(self, layer_sizes, weights=[]):

        # generate layers 
        for i in layer_sizes:
            self.layers.append(Layer(i))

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
                
                print(f"layer {i}")
                print(weights[i])
                layer.set_weights(weights[i])
                print(i)
            

    def feed_foward(self, input=[]):

        return self.layer[0].feed_foward(input)
        

    def backprop(self, cost):
        for layer in reversed(self.layers):
            for neuron in layer:
                neuron.update_values() 

