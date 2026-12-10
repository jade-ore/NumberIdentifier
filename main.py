class Network:
    layers = []
    def __init__(self, *args):

        # generate neurons 
        for i in args:
            layer = []
            for j in range(i):
                layer.append(Neuron())
            self.layers.append(layer) 

        # generate weights
        for index, layer in enumerate(self.layers):
            if index == 0:
                print("pas")
                continue
            prev_neurons = self.layers[index - 1] 
            for neuron in layer:
                print(index, layer)
                neuron.prev_neurons = prev_neurons
                for i in range(len(prev_neurons)):
                    neuron.weights.append(0)

            print(" el end ")
            print(self.layers)

class Neuron:
    bias = 0
    value = 0
    prev_neurons = []
    weights = []
    def __init__(self, bias=0):
        self.bias = bias

    def __repr__(self):
        return f"Neuron(b: {self.bias} w: {self.weights})"

    
cool = Network(1, 2, 1)