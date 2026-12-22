from neural_network.networks import Network
from neural_network.MNISTDataReader import MnistDataReader

numbers = MnistDataReader("MNISTDataset/train-labels.idx1-ubyte",
                          "MNISTDataset/train-images.idx3-ubyte",
                          "MNISTDataset/t10k-labels.idx1-ubyte",
                          "MNISTDataset/t10k-images.idx3-byte")

numbers.get_file_data()
print("files read")
training_array = []
for i in range(len(numbers.training_images)):
    outputs = [0] * 10
    outputs[numbers.training_labels[i] - 1] = 1
    training_array.append([numbers.training_images[i], outputs])

print("prepared training data")

number_network = Network([784, 128, 128, 10])
print("training number set")
number_network.train(training_array[:10000], 100)

print("exporting weights and biases")
number_network.export_weights()