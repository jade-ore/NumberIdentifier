from neurons import Neuron

class Layer:
    next_layer = None
    prev_layer = None
    neurons = []
    size = 0

    def __init__(self, num_neurons):
        self.size = num_neurons
        neurons = []
        for i in range(num_neurons):
            neurons.append(Neuron())
        self.neurons = neurons
         
    def generate_weights(self):
        num_weights = self.prev_layer.size
        for neuron in self.neurons:
            neuron.generate_weights(num_weights)

    def feed_foward(self, input):
        output = []
        if self.prev_layer:
           for neuron in self.neurons:
               output.append(neuron.get_value(input))
        else:
            for i, val in enumerate(input):
                value = self.neurons[0].sigmoid(input=val)
                output.append(value)
                self.neurons[i].value = value

        print(output)
        if self.next_layer:
            return self.next_layer.feed_foward(output)
        else:
            return output

    def set_weights(self, weights):
        for i, neuron in enumerate(self.neurons):
            neuron.set_weights(weights[i])
            print(neuron)

    def __repr__(self):
        return f"Layer with size {len(self.neurons)}"