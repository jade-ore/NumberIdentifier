from game.awesomegame import Game
from neural_network.networks import Network
from neural_network.MNISTDataReader import MnistDataReader


cool_game = Game()
running = True

smart_smart_brain = Network([784, 128, 128, 10])
numbers = MnistDataReader("MNISTDataset/train-labels.idx1-ubyte", "MNISTDataset/train-images.idx3-ubyte" \
                          , "MNISTDataset/t10k-labels.idx1-ubyte", "MNISTDataset/t10k-images.idx3-ubyte")

numbers.get_file_data()


print(numbers.training_images[0])

while running:

    cool_game.draw_frame()

    if cool_game.running == False:
        running = False

    cool_game.draw_image(numbers.training_images[0])

    cool_game.render()

cool_game.end()